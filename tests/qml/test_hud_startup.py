#!/usr/bin/env python3
"""Exercise the production preview HUD binding from first caption through source close."""
from pathlib import Path
import sys
from PySide6.QtCore import Property

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_video_overlay import Bridge, QGuiApplication, QQmlApplicationEngine, QQuickWindow, QUrl, ROOT, wait


app = QGuiApplication([])
engine = QQmlApplicationEngine()
class StartupBridge(Bridge):
    hdr_subtitle_nits = 203
    custom_hud_enabled = 0
    hud_config = dict(version=1, modules={name: dict(x=.4, y=.7, scale=.75) for name in (
        'dialogue', 'npc', 'lyrics', 'policeStatus', 'policeRadio')})

    @Property('QVariantMap', notify=Bridge.preferencesChanged)
    def preferences(self):
        return dict(gameSubSize=1, gameSubLyricsPosition=1, gameSubPoliceRadioPosition=2,
                    gameSubCustomHudEnabled=self.custom_hud_enabled, gameSubHdrSubtitleNits=self.hdr_subtitle_nits)

    @Property('QVariantMap', notify=Bridge.hudConfigChanged)
    def gameSubHudConfig(self):
        return self.hud_config


bridge = StartupBridge()
bridge.caption = {}
engine.rootContext().setContextProperty('veyra', bridge)
warnings = []
engine.warnings.connect(lambda rows: warnings.extend(str(row) for row in rows))
source = (ROOT / 'qml/Veyra/Main.qml').read_text()
start = source.index('    readonly property var gameSubHudConfig:')
end = source.index('    // Where the picture sits', start)
harness = '''import QtQuick
Window {
    id:root; width:960; height:640; visible:true
    property string page:"min"
    property string shownPage:"min"
    property bool onboardingActive:false
    QtObject { id:toast; function show(message, persistent) {} }
    Item { id:videoHost; width:root.width-40; height:540 }
''' + source[start:end] + '\n}'
engine.loadData(harness.encode(), QUrl.fromLocalFile(str(ROOT / 'qml/Veyra/StartupTest.qml')))
assert engine.rootObjects(), warnings
owner = engine.rootObjects()[0]
wait(100)
assert not owner.findChildren(QQuickWindow), 'The preview HUD must not create a second window'
assert bridge.preview_states[-1]['active'] and not bridge.preview_states[-1]['caption']
assert bridge.preview_states[-1]['position'] == 'belowOfficial'
assert bridge.preview_states[-1]['layout']['videoRect'].width() == 920
bridge.caption = dict(visible=True, source='radio', original='First startup caption', translation='首次启动字幕')
bridge.captionChanged.emit()
wait()
assert bridge.preview_states[-1]['caption'] == bridge.caption
assert bridge.preview_states[-1]['pixelRatio'] == owner.devicePixelRatio()
assert bridge.preview_states[-1]['hdrWhiteNits'] == 203
assert bridge.preview_states[-1]['customLayout'] is None, 'A file alone must not override presets'
assert bridge.preview_states[-1]['musicPosition'] == 'left'
assert bridge.preview_states[-1]['policeRadioPosition'] == 'aboveMinimap'
assert not bridge.recorded_states
bridge.include_hud = True
bridge.recordingChanged.emit()
bridge.custom_hud_enabled = 1
bridge.preferencesChanged.emit()
wait()
assert bridge.preview_states[-1]['customLayout'] == bridge.gameSubHudConfig, warnings
assert bridge.recorded_states[-1]['customLayout'] == bridge.gameSubHudConfig
bridge.hdr_subtitle_nits = 100
bridge.preferencesChanged.emit()
wait()
assert bridge.preview_states[-1]['hdrWhiteNits'] == 100
assert bridge.preview_states[-1]['caption'] == bridge.caption
assert bridge.preview_states[-1]['customLayout'] == bridge.gameSubHudConfig
bridge.custom_hud_enabled = 0
bridge.preferencesChanged.emit()
wait()
for states in (bridge.preview_states, bridge.recorded_states):
    assert states[-1]['customLayout'] is None
    assert states[-1]['musicPosition'] == 'left' and states[-1]['policeRadioPosition'] == 'aboveMinimap'
bridge.custom_hud_enabled = 1
bridge.hud_config = {}
bridge.hudConfigChanged.emit()
bridge.preferencesChanged.emit()
wait()
assert bridge.preview_states[-1]['customLayout'] is None and bridge.recorded_states[-1]['customLayout'] is None
bridge.include_hud = False
bridge.recordingChanged.emit()
recorded_count = len(bridge.recorded_states)
bridge.gameSubEnabled = False
wait()
assert bridge.preview_states[-1] == {'active':False}
bridge.gameSubEnabled = True
wait()
assert bridge.preview_states[-1]['caption'] == bridge.caption
assert bridge.preview_states[-1]['hdrWhiteNits'] == 100
bridge.caption = {}
bridge.captionChanged.emit()
wait()
assert not bridge.preview_states[-1]['caption']
owner.setWidth(1280)
wait()
assert bridge.preview_states[-1]['layout']['videoRect'].width() == 1240
bridge.caption = dict(visible=True, source='radio', original='Next caption', translation='下一条字幕')
bridge.captionChanged.emit()
wait()
assert bridge.preview_states[-1]['caption'] == bridge.caption
bridge.source_present = False
bridge.snapshotChanged.emit()
wait()
assert bridge.preview_states[-1] == {'active':False}
assert len(bridge.recorded_states) == recorded_count and not warnings, warnings
engine.deleteLater()
wait()
print('PRODUCTION_INLINE_HUD_STARTUP_AND_VIEWPORT_PASS')
