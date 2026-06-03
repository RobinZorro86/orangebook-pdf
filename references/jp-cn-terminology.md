# 日中电商术语对照表（橙皮书翻译用）

> 2026-05-31 实战积累。橙皮书 V2.0 日中混合版→纯中文版翻译时整理的术语对照。
> 适用于日本电商/独立站/跨境电商领域文档的日中翻译。

## 使用方式

1. 交给 subagent 逐段重写翻译时，将此文件内容注入 prompt
2. 首次出现术语时标注日文原文，如"简易海外销售（かんたん海外販売）"
3. 后续统一用中文

## 电商核心术语

| 日文 | 中文 | 备注 |
|------|------|------|
| 開設 | 开设 | 店铺开设 |
| 販売 | 销售 | |
| 決済 | 支付/结算 | 取决于语境 |
| 送料 | 运费 | |
| 手数料 | 手续费 | |
| 無在庫 | 无库存 | 无库存销售模式 |
| 月額 | 月费 | |
| 店舗 | 店铺 | |
| 入金 | 收款 | |
| 出荷 | 发货 | |
| 料金 | 费用/价格 | |
| 集客 | 引流获客 | |
| 拡張 | 扩展 | 扩展功能 |
| 必須 | 必须 | |
| 登録 | 注册 | |
| 利用 | 使用 | |
| 対応 | 支持 | 兼容/支持 |
| 設定 | 设置 | |
| 制限 | 限制 | |
| 無料 | 免费 | |
| 有料 | 付费 | |
| 自動 | 自动 | |
| 搭載 | 内置/标配 | 标配指全店默认 |
| 向け | 面向 | |
| 税込 | 含税 | |
| 税抜 | 不含税 | |
| インボイス制度 | 发票制度 | 首次标注原词 |
| ネコポス | 猫包裹 | Yamato运输服务 |
| デジタル商品 | 数码商品 | 数字下载商品 |
| カゴ落ち | 购物车放弃 | 购物车挽回 |
| スタンダード | Standard | BASE方案名 |
| グロース | Growth | BASE方案名 |
| 損益分岐点 | 盈亏平衡点 | |
| 初心者 | 新手 | |
| 推奨 | 推荐 | |
| 連携 | 对接/关联 | |
| 世界観 | 品牌调性 | 不是"世界观" |

## 常见翻译陷阱

| 日文写法 | ❌ 错误翻译 | ✅ 正确翻译 | 原因 |
|---------|-----------|-----------|------|
| 枠 | 框 | 额度/方案 | "免费枠"=免费额度 |
| 検討 | 检讨 | 评估/考虑 | 中文"检讨"=自我批评 |
| 月商 | 月商 | 月销售额 | 中文不常用"月商" |
| ・ | ・ | · | 日式中点→中文间隔号 |
| 開封の儀 | 开封之仪 | 开箱仪式 | 电商语境 |
| 世界観 | 世界观 | 品牌调性 | 不是哲学概念 |
| 推奨層 | 推荐层 | 推荐人群 | "层"不自然 |
| リピート購買 | 重复购买 | 复购 | 更简洁 |
| かんたん海外販売 | 简单海外销售 | 简易海外销售 | BASE功能名 |

## subagent 翻译质量验证脚本

```python
import re

def verify_pure_chinese(filepath):
    """验证文件不含日文假名/韩文/俄语"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    jp = len(re.compile(r'[\u3040-\u309F\u30A0-\u30FF]').findall(content))
    kr = len(re.compile(r'[\uAC00-\uD7AF\u1100-\u11FF\u3130-\u318F]').findall(content))
    ru = len(re.compile(r'[\u0400-\u04FF]').findall(content))
    
    assert jp == 0, f"Found {jp} Japanese kana characters"
    assert kr == 0, f"Found {kr} Korean characters"
    assert ru == 0, f"Found {ru} Cyrillic characters"
    
    import os
    fsize = os.path.getsize(filepath)
    assert fsize < 66000, f"File too large: {fsize} bytes (limit 66KB)"
    
    print(f"✅ Pure Chinese verified: {fsize:,} bytes, JP=0, KR=0, RU=0")
```