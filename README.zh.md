# 二手车价格预测应用

[English](README.md) | **简体中文**

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B.svg)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Library-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-150458.svg)
![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243.svg)
![Machine Learning](https://img.shields.io/badge/Focus-Machine%20Learning-red.svg)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen.svg)

这是一个基于 **Streamlit** 的 Web 应用，可根据二手车的主要参数预测其价格。应用加载预训练的 **Scikit-learn** 模型，接收用户输入的车辆信息，并以多种货币显示估算价格。界面支持**英文**和**中文**。

🚀 **在线演示：** [uc-predictor.streamlit.app](https://uc-predictor.streamlit.app/?lang=zh)（[英文版](https://uc-predictor.streamlit.app/?lang=en)）

本项目是我此前机器学习项目 [used_cars_ml](https://github.com/compuser21/used_cars_ml) 的部署环节，模型的训练、对比和调优均在该项目中完成。

---

## 项目概述

本应用将训练好的回归模型做成一个简单易用的交互式工具。无需运行 Notebook，任何人只要输入车辆信息，几秒钟即可得到价格估算。

**目标：** 用户输入车辆特征后，立即看到预测的市场价格。

---

## 功能特点

- 基于 Streamlit 构建的简洁双栏界面
- 车辆主要参数的输入表单
- 一键即时预测价格
- 以**人民币（CNY）**、**美元（USD）**、**阿塞拜疆马纳特（AZN）** 和 **印度卢比（INR）** 显示价格
- 在预测结果旁以摘要卡片展示所选车辆信息
- 支持中英文切换
- 已部署至 Streamlit Community Cloud

---

## 本地化

使用标题下方的 **EN / 中文** 开关切换语言。默认语言为英文。

所选语言会保存在 URL 中，因此可以分享以指定语言打开的链接：

- 英文：`https://uc-predictor.streamlit.app/?lang=en`
- 中文：`https://uc-predictor.streamlit.app/?lang=zh`

界面文本存放在 `locales/en.json` 和 `locales/zh.json` 中，由 `i18n.py` 负责加载。如果某个翻译缺少对应的键，则显示英文文本。

---

## 输入特征

| 特征 | 输入方式 | 取值范围 |
| ---- | -------- | -------- |
| 汽车品牌 | 下拉菜单 | Maruti、Hyundai、Honda、Tata、Renault、KIA、Mahindra、Ford、Volkswagen、Nissan、MG、Toyota、Datsun、Skoda、Jeep |
| 生产年份 | 滑块 | 2010 – 2026 |
| 行驶里程（公里） | 数字输入框 | 0 – 500,000 |
| 发动机排量（CC） | 数字输入框 | 500 – 3000 |
| 变速箱 | 下拉菜单 | 手动 / 自动 |
| 车主次数 | 下拉菜单 | 第一任 / 第二任 / 第三任车主 |

---

## 工作原理

```
用户输入（Streamlit 表单）
        ↓
特征预处理（prediction.py）
  - 类别特征编码（品牌、变速箱、车主次数）
  - 特征缩放
        ↓
预训练模型（models/）
        ↓
预测价格（INR）
        ↓
货币换算（INR → CNY / USD / AZN）
        ↓
在应用中显示结果
```

模型使用 Kaggle 数据集 [Cars India Pre-Owned](https://www.kaggle.com/datasets/mrmars1010/cars-india-pre-owned) 训练，因此原始预测值以**印度卢比（INR）**为单位。

---

## 货币换算

模型预测的价格以印度卢比为单位，应用随后按 `main.py` 中写定的固定汇率进行换算：

| 货币 | 汇率（1 INR =） |
| ---- | --------------- |
| CNY 🇨🇳 | 0.0726 |
| USD 🇺🇸 | 0.0109 |
| AZN 🇦🇿 | 0.0185 |

> 这些汇率是硬编码的，不会自动更新。如需使用最新汇率，请在 `main.py` 中修改。

---

## 项目结构

```
used_cars_predictor/
│
├── .devcontainer/       # 开发容器配置
├── .streamlit/          # Streamlit 配置
├── locales/             # 界面翻译文件（en.json、zh.json）
├── models/              # 保存的预训练模型文件
├── cars.csv             # 清洗后的数据集
├── main.py              # Streamlit 应用（用户界面）
├── i18n.py              # 语言切换与翻译辅助函数
├── prediction.py        # 预处理与预测逻辑
├── requirements.txt     # Python 依赖
└── README.md
```

---

## 环境依赖

主要使用的库：

- streamlit
- pandas
- numpy
- scikit-learn
- joblib

安装命令：

```
pip install -r requirements.txt
```

---

## 运行方法

最简单的方式是直接打开[在线应用](https://uc-predictor.streamlit.app/?lang=zh)。如需在本地运行：

克隆仓库：

```
git clone https://github.com/compuser21/used_cars_predictor.git
cd used_cars_predictor
```

安装依赖：

```
pip install -r requirements.txt
```

启动应用：

```
streamlit run main.py
```

然后打开终端中显示的本地地址（通常为 `http://localhost:8501`）。

---

## 使用步骤

1. 选择语言（**EN** 或**中文**）。
2. 选择**汽车品牌**。
3. 用滑块设置**生产年份**。
4. 输入**行驶里程**和**发动机排量**。
5. 选择**变速箱**类型和**车主次数**。
6. 点击**预测**按钮。
7. 在**预测结果**栏查看估算价格。

---

## 局限性

- 模型仅支持下拉菜单中的 15 个品牌以及上文所列的取值范围。
- 训练数据来自印度二手车市场，因此换算出的价格对其他市场仅具粗略参考意义。
- 未考虑燃料类型、车况、事故记录和所在城市等特征。
- 汇率是固定的，并非实时汇率。
- 结果仅为**估算值**，不构成官方估价。

---

## 主要收获

- 将训练好的机器学习模型从 Notebook 落地为可用的 Web 应用。
- 保证应用中的预处理与训练流程完全一致。
- 使用 JSON 翻译文件实现中英文本地化。
- 将应用部署到 Streamlit Community Cloud。
- 使用 Streamlit 的分栏、容器和控件构建交互式界面。
- 将界面（`main.py`）与预测逻辑（`prediction.py`）分离。

---

## 未来改进

- 通过 API 获取实时汇率。
- 增加更多输入特征（燃料类型、保险、保养记录）。
- 升级为性能更强的模型（调优后的 Gradient Boosting、XGBoost / LightGBM）。
- 显示价格区间，而非单一数值。

---

## 相关项目

- [used_cars_ml](https://github.com/compuser21/used_cars_ml)：模型训练、对比、调优与评估。

---

## 作者

- Li Zhao（compuser21）
- 志向：数据分析师 / 机器学习工程师
- 专注领域：数据分析、机器学习及实际数据项目
- [GitHub：@compuser21](https://github.com/compuser21)
