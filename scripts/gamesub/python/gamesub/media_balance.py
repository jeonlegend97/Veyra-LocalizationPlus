"""Left/right evidence at peaks matched to one media recording and position."""
import numpy as np

from .vendor import stft


MEDIA_CHANNELS = frozenset(('radio', 'podcast', 'music'))
MEDIA_STEREO_LIMIT_DB = 8.
_HOP = 256
_WINDOW = np.hanning(514)[1:-1]


def media_stereo_suppressed(match):
    difference = getattr(match, 'media_stereo_difference_db', None)
    # An exactly 8dB float32 gain can differ by a fraction of a micro-dB.
    return difference is not None and abs(difference) > MEDIA_STEREO_LIMIT_DB+1e-6


def matched_stereo_difference(window, cfg, count, hits):
    """Return (absolute dB difference, supported points), or (None, 0).

    `hits` contains only (hash, query frame) pairs aligned with the selected
    recording in the fingerprint matcher. It is not a whole-mix RMS gate or
    exact waveform separation: interference on those same peaks can remain.
    """
    if window is None:
        return None, 0

    def spectra():
        pcm = window.pcm(cfg, multichannel=True)[-count:]
        if pcm.ndim != 2 or pcm.shape[1] < 2 or len(pcm) < 512:
            return None
        if window.channel_mask:
            speakers = [1 << bit for bit in range(18) if window.channel_mask & (1 << bit)]
            if len(speakers) != pcm.shape[1] or 1 not in speakers or 2 not in speakers:
                return None
            columns = speakers.index(1), speakers.index(2)
        elif pcm.shape[1] == 2:
            columns = 0, 1
        else:
            return None
        return np.stack([abs(stft.stft(pcm[:, c], 512, _HOP, _WINDOW).T[:, :256])**2
                         for c in columns], axis=-1)

    power = window.once(('media-stereo-spectrum', cfg.rate, count), spectra)
    if power is None:
        return None, 0
    frames = len(power)
    first = max(1, frames-1-round(.5*cfg.rate/_HOP))
    points = set()
    for h, t in hits:
        h, t = int(h), int(t)
        f = h >> 12
        g = f+(((h >> 6)+32) % 64-32)
        for frame, frequency in ((t, f), (t+(h & 63), g)):
            if first <= frame < frames-1 and 4 <= frequency < 255:
                points.add((frame, frequency))
    if (len(points) < 4 or len({f for _, f in points}) < 2
            or len({t for t, _ in points}) < 2):
        return None, 0
    # The lookup combines +/-1-frame fingerprint phases. Sum the same small
    # neighborhood in each channel, then take a robust median across distinct
    # target peaks so one loud unrelated frequency cannot dominate the gate.
    levels = np.array([power[t-1:t+2, f-1:f+2].sum(axis=(0, 1)) for t, f in sorted(points)])
    valid = np.isfinite(levels).all(axis=1) & (levels.max(axis=1) > 1e-20)
    levels = levels[valid]
    if len(levels) < 4:
        return None, 0
    ratios = 10*np.log10(np.maximum(levels[:, 0], 1e-20)/np.maximum(levels[:, 1], 1e-20))
    return abs(float(np.median(ratios))), len(levels)
