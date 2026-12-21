# MH370 首轮实测报告

[English](PILOT.md) · [项目首页](README.zh-CN.md) · [检查标准](CHECKS.md) · [原始计算输出](pilot-results.json)

**2026 年 12 月 21 日 · 暂缓给海域排序。** 现有模型能复现地面校准，也能排除部分简化航迹，但对飞机爬升时的信号预测仍有明显偏差。用一次未参与初筛的通话再次检验后，仍有 343 组设定符合筛选条件。

本次工作由 AI 辅助提取公开记录和编写代码，数值结果由本地 Python 计算。未使用收费 API，未进行独立人工盲测。没有找到新残骸或确认坠机坐标。

## 一次通话能提供多少约束

先用卫星通信的时延偏移量（BTO）计算飞机到卫星的距离，再检查各条假设航迹预测的频率偏移量（BFO）与实测值相差多少。以下时间均为 UTC，跨越 2014 年 3 月 7 日和 8 日。

| 步骤 | 符合条件的组合数 | 判断依据 |
| --- | ---: | --- |
| 构造航迹 | 1,066 | 从 19:41 测距弧线上的 41 个起始纬度出发，各测 26 种恒定地速，逐段求与后续测距弧的南向交点。 |
| 检查五次例行握手 | 489 | 19:41、20:41、21:41、22:41、00:11 每次预测频偏与实测值的绝对差都不超过 7 Hz。 |
| 检查 23:14 的通话 | 343 | 先前未用于构造或筛选航迹。按 29 次接收的实际时刻分别计算，平均频偏误差绝对值不超过 7 Hz。 |

**通话排除了其中 146 组设定。** 但如果把第一轮容差改为 5 Hz 或 9 Hz，初筛通过数就分别变成 140 和 865。各组合没有概率权重，不能把通过比例理解为飞机落在某处的概率。通话记录同属一个通信系统，和握手可能共用偏差。

依据 [Ashton 等人第 6.2 节及表 9][paper]，起始纬度从南纬 4° 到北纬 6°，间隔 0.25°，地速 375–500 节，间隔 5 节。固定高度 10 公里，按半径 6,371 公里的球面推进，按 WGS84 椭球计算信号距离。测距弧由观测直接构造，拟合这些距离本身不构成验证。各段交点处采用进出航向的圆均值，首点采用出航方向。卫星及地面站频率修正取表 9 的近似值，通话期间固定为 −33 Hz。

## 最后 8 秒

[马方通信日志第 41 页][log41]记录了 00:19:29.416 的登录请求和 00:19:37.443 的确认消息，相隔 8.027 秒。全部 489 条初筛航迹都用于下面两项诊断。

- 按平飞延续，第一条消息的预测频偏比实测 182 Hz 高 **67.2–81.6 Hz**。这个模型没有解释末段信号。[澳方分析][descent]另外考虑了振荡器预热、航向和下降率。不能据此锁定下降方式。
- 对第一条时延按论文扣除一次 4,600 微秒，得到 18,400 微秒。由第一条位置沿原航向外推到第二条，根据[澳方给出的经验修正周期][timing]取最接近预测值的整数倍 4，得到 18,380 微秒。修正值减预测值的中位数为 **−25.74 微秒**。若仅将周期换为硬件时钟的 7,812.5 微秒，中位数变为 **+4.26 微秒**。后者只用于比较。倍数选择依赖模型，且原始时延量化步长为 20 微秒，不宜用残差正负推断运动方向。

## 已知航段暴露的误差

用[论文表 2–3][paper]的 17 条地面记录复算，平均时钟偏差为 −495,679.29 微秒，最大往返路径误差为 17.69 公里。另用前 11 条和插值星历拟合偏差，最后 6 条单程斜距误差的均方根为 **4.68 公里**。这是静止目标到卫星的测距误差，与海面位置精度不同。

| 接收时刻 | 初始斜距误差 | 平飞频偏误差 | 事后改用机载报文的斜距误差 | 加入分段平均爬升后的频偏误差 |
| --- | ---: | ---: | ---: | ---: |
| 16:42:31.906 | +5.25 km | −20.21 Hz | +6.58 km | +23.57 Hz |
| 16:55:53.407 | −4.99 km | −33.44 Hz | −3.21 km | −3.21 Hz |
| 17:07:19.407 | −11.24 km | −1.13 Hz | −6.68 km | −0.92 Hz |

斜距误差取几何距离减时延推算距离，频偏误差取预测减实测。初始检查使用论文给出的早期位置与假设高度。后两列用[机载报文截图][acars]中间隔五分钟的经纬度、高度线性插值并估算速度，气压高度近似作椭球高。最后一条需向前外推 36.407 秒。第一条的瞬时爬升无法由五分钟均值充分解释。初始超限记录保留，后两列属于事后分析。

**待复核的原始资料差异。** 对于 17:06:43，[马方报告的报文截图][acars]显示东经 102.813°，[表 1.9A][summary]和[表 2.4A][summary2]写作东经 102.713°。前一条记录的经度也有同方向差异。分别沿这两组记录外推，位置相隔约 11.1 公里，斜距误差分别为 −6.68 和 −14.43 公里。此前已有[社区勘误记录][errata]。这是已知航段的输入差异，不能把 11.1 公里直接加到第七弧线上。

## 复核记录与下一步

- [接收记录](receptions.csv)收录 3 条早期观测、11 条后续 R 信道消息和两通电话共 80 条 C 信道接收。原先的 [13 条摘要](satcom-review.csv)均匹配。两个通话均值为 87.82 和 217.28 Hz。相同时间的不同信道记录分别保留。两版通信日志来自同一批观测。
- [GA 的 20 条报告明细](ga-review.csv)对应 81,315 个文件和 8 个测线名上的 11 个目标。[历史审查][ga]中，23.88 平方公里列入缺口类别，另有 48.91 平方公里检出受限。约 21.7 平方公里狭长区域已包含在后者中。项目尚未核实后续补扫情况，也未取得原始声呐影像。
- **下一步优先查证**更高时间分辨率的早期航迹与垂直速度，同时在 [AusSeabed][portal] 核对 `Z2L8N` 的原始文件、传感器、方向和有效扫描边界。若缺少逐次扫描资料，保持覆盖情况未知。完整粒子滤波、风场、燃油、漂移、海底影像分析和 AI 盲测尚待开展。

## 复现

在仓库根目录使用 Python 3.10 或更高版本，无需联网或安装第三方依赖。先运行测试以核对已提交结果，再生成新结果。输入来源与处理规则见[英文版数据说明](PILOT.md#data-provenance)。

```sh
python3 -m unittest -v
python3 pilot.py
```

[paper]: https://doi.org/10.1017/S037346331400068X
[log]: https://www.mot.gov.my/en/Laporan%20MH%20370/MH370%20Data%20Communication%20Logs.pdf
[log41]: https://www.mot.gov.my/en/Laporan%20MH%20370/MH370%20Data%20Communication%20Logs.pdf#page=41
[au]: https://www.atsb.gov.au/sites/default/files/media/5772619/public_mh370-data-communication-logs.pdf
[dst]: https://www.atsb.gov.au/sites/default/files/media/5733804/Bayesian_Methods_MH370_Search_3Dec2015.pdf#page=99
[timing]: https://www.atsb.gov.au/sites/default/files/media/5747317/ae2014054_mh370-definition_of_underwater_search_areas_3dec2015_update.pdf#page=24
[descent]: https://www.atsb.gov.au/sites/default/files/media/5773389/ae-2014-054_mh370-search-and-debris-update_aug2017.pdf#page=6
[acars]: https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf#page=160
[summary]: https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf#page=159
[summary2]: https://www.mot.gov.my/en/MH370%20Investigation%20Report/01-Report/MH370SafetyInvestigationReport.pdf#page=423
[errata]: https://www.mh370wiki.net/Communications%3A9M-MRO_Position_Report
[ga]: https://www.atsb.gov.au/sites/default/files/2024-02/mh370-data-review-2022-final-report-v2.pdf#page=6
[portal]: https://www.ausseabed.gov.au/data
