# 媒体字幕的左右声道差过滤

2026-12-08，基于 `dev-26.12.8` 的 `24232f0fb830ec5bb722c5f361a6e4a61feb75e0`。

用户希望过滤人在车外听到的车辆电台漏声。初版阈值为 5 dB；用户随后指定改为 **8 dB**，本次在初版提交 `500982e6` 上更新。实现按当前识别到的内容分别估计左右差；整段游戏混音的音量差不参与门控。

## 规则与取样

- 仅为 `radio`、`podcast`、`music` 资源计算媒体左右差。绝对差大于 8 dB 时立即隐藏对应字幕和音乐歌词；隐藏后，连续取得至少 1.5 秒有效且小于或等于 8 dB 的新测量，才恢复显示。恰好 8 dB 使用 0.000001 dB 的浮点容差。
- 从指纹匹配中取出与当前音轨 ID、播放位置一致的命中，解码其时频峰。仅使用最近约 0.5 秒内、避开补边边界的峰，要求至少 4 个不同点，覆盖至少 2 个频点、2 个时间点。
- 在原始左右声道的同一时频位置，分别对 3×3 邻域求能量；计算各点的 `10 log10(L/R)`，对有符号差取中位数后取绝对值。共享同一采集窗口的频谱缓存。
- 立体声输入使用左右两列；有有效 WAVE 声道掩码的多声道输入使用前左、前右。单声道、未知多声道布局、缺少前左/前右、没有足够匹配点时视为测量缺失，不退回整段混音的左右差。尚未触发隐藏时不因测量缺失而隐藏；已经隐藏时继续隐藏，并中断恢复计时。
- 普通指纹库、紧凑指纹库、流式识别的最终独立指纹见证均携带测量结果。旧单库协议同样保留原始声道用于测量。没有可用测量的续接证据也按证据不足处理。
- 隐藏只改变显示许可，保留原有音轨和识别时钟；恢复均衡后按当前进度显示。旧协议的字幕阅读保留不能绕过当前的超限结果。NPC 对白和警频不使用此门控。

这是在目标内容匹配峰上的来源相关估计，尚未分离出完整的节目波形。同一时频位置上的其他声音仍可能影响测量；音乐本身的立体声编排也可能超过阈值。车外声源位于正前或正后时，左右差也可能很小。因此，8 dB 是用户选定的过滤规则，不能等同于车辆内外状态判定或屏幕坐标恢复。

## 2026-12-09 反复显隐修复

用户报告下车后即使人物和镜头都保持不动，字幕仍会短暂消失，随后反复出现和消失。代码复现了两条相关路径：超限后缺失测量被直接放行；单个小于阈值的测量立即恢复，下一次超限又隐藏。新增两项实际多库识别/出字回归，在修复前出现 13 个失败子场景，覆盖普通、流式路径和三类媒体。

修复为每个识别引擎保存当前播放事件的隐藏状态。保持 8 dB 阈值，超限立即隐藏，连续有效均衡 1.5 秒才恢复；缺失、超限、间隔超过正常查询周期的 1.6 倍都会中断恢复计时。仅按新音频观测推进，重复读取显示状态和沿用的旧匹配不推进计时。短暂丢失或同一播放事件重新识别不会解除隐藏；确认切换到另一音轨、同一音轨跳播或输入重置时清除旧状态。字幕和歌词共用该状态，保持原有播放进度。

另补一项旧证据、观测间隔、切换、跳播和重置测试。该验证使用合成音频及缺失/波动测量注入，未取得用户本次实机录音，不能宣称已完成游戏现场验收。

修复后的专用测试共 15 项。当前工作树运行下列相关回归共 **101 项，100 通过，1 跳过**；跳过项仍为未构建的 stream native DLL：

```sh
PYTHONPATH=scripts/gamesub/python:scripts/gamesub:scripts/gamesub/tests \
  python -m unittest test_media_stereo_gate test_multi_resources \
  test_stereo_resources test_music_continuity test_music_stream \
  test_recognition_groups test_veyra_worker test_recognition \
  test_speech_overlap test_stage_runtime test_police_reading -q
```

为避免依赖工作树中其他尚未提交的设置和字幕改动，从 `4de31ca7` 提取源码，仅应用本次六文件补丁，在独立候选目录复验 `test_media_stereo_gate test_multi_resources test_music_continuity test_veyra_worker test_police_reading`，**76 项全部通过**。隔离验证第一次遗漏既有 `scripts/split_resource_pack.py`，且紧凑库首次运行触发 3 秒测试等待超时；补齐 HEAD 中的测试依赖并复验后通过，未修改产品超时或放宽断言。候选与补丁位于本机 `GTA6Sub/local/media-stereo-flash-20261209/`。未构建或安装 Windows 运行包。

## 本次验证

在 macOS 执行以下相关回归；Python 使用现有的 `GTA6Sub/local/police-gameplay-validation-20261203/venv/bin/python`：

```sh
PYTHONPATH=scripts/gamesub/python:scripts/gamesub:scripts/gamesub/tests \
  python -m unittest test_media_stereo_gate test_multi_resources \
  test_stereo_resources test_music_continuity test_music_stream \
  test_recognition_groups test_veyra_worker test_recognition \
  test_speech_overlap test_stage_runtime -q
```

初版 5 dB 的回归结果：**84 项，83 通过，1 跳过**。跳过项为 `test_music_stream.MusicStreamTests`，原因是环境未构建 stream native DLL。专用测试的流式路径使用确定性候选桩，实际执行 `BroadcastStreamEngine`、指纹位置校验、独立音轨见证、跟踪和出字；不表示已经验证该 DLL。

专用 12 项测试覆盖阈值和左右互换、真实匹配峰测量、紧凑库、多声道前左/前右布局、无测量策略、干扰声、各媒体独立门控、音乐恢复时钟、普通/流式路径、字幕协议清屏和 NPC/警频保持。8 dB 修订更新边界样例为 7.99/8/8.01 dB，超限场景使用 10 dB 输入；定向复验命令为 `python -m unittest test_media_stereo_gate -q`，**12 项全部通过**。

另外，初版对 6 首现有游戏原曲各抽取 12 秒，在每秒结束位置检查 10 个窗口，另做右声道衰减 8 dB 的对照。沿用已保存的逐窗口测量值，按当前 8 dB 阈值重新计数：

| 输入 | 窗口数 | 可测量 | 证据不足 | 大于 8 dB |
| --- | ---: | ---: | ---: | ---: |
| 原曲自然立体声 | 60 | 56 | 4 | 0 |
| 原曲右声道额外衰减 8 dB | 60 | 53 | 7 | 35 |

自然立体声此前触发 5 dB 规则的《Prove It To You》窗口估计为 6.86 dB，在当前 8 dB 规则下允许显示。原曲已有左右差，因此额外衰减 8 dB 不代表最终估计必定大于 8 dB。上述只是限定片段探针，不是游戏车内/车外准确率。逐窗口原始结果保留在本机 `GTA6Sub/local/media-stereo-gate-20261208/original-song-probe.json`，原曲未加入源码。

本次交付源码和本地 dev 提交；未构建、安装 Windows 运行包，未进行游戏实机验收，也未推送远端或发布。
