# 🚀 用 Vercel 一锅端部署（不用绑卡）

## 📁 新项目结构

```
recipe-helper-vercel/        ← 这是要上传到 GitHub 的内容
├── api/
│   └── generate-recipe.py   ← 后端代码（Vercel 自动识别）
├── index.html               ← 前端页面
├── manifest.json            ← PWA 配置
├── sw.js                    ← 离线缓存
├── icon-192.png
├── icon-512.png
├── requirements.txt         ← Python 依赖
└── vercel.json              ← Vercel 配置（关键文件）
```

---

## 🎯 部署步骤（很简单）

### 第 1 步：上传新代码到 GitHub

回到你的 GitHub 仓库 `recipe-helper-cloud`：

1. **删掉旧文件**（可选）：把仓库里现有的 `recipe-helper-cloud/` 文件夹删了
   - 在仓库主页点进 `recipe-helper-cloud/` 文件夹
   - 一个一个文件点进去，右上角"删除"图标删除
   - **或者更简单**：先不删，直接覆盖上传也行（Vercel 会从仓库根目录找 `vercel.json`）

2. **上传新的 8 个文件**：
   - 仓库主页 → "Add file" → "Upload files"
   - 把 `recipe-helper-vercel` 文件夹里的所有 8 个文件拖进去
   - **不要套文件夹**，直接 8 个文件平铺
   - Commit changes

### 第 2 步：登录 Vercel

1. 打开 https://vercel.com
2. 点 "Sign Up" → 选 **"Continue with GitHub"**
3. 授权 Vercel 访问你的 GitHub

### 第 3 步：导入项目

1. 进入 Vercel Dashboard 后点 **"Add New"** → **"Project"**
2. 找到你的 `recipe-helper-cloud` 仓库，点 **"Import"**
3. 配置项目：
   - **Framework Preset**: Other
   - **Root Directory**: `./` （根目录，留空也行）
   - **Build Command**: 留空
   - **Output Directory**: 留空

### 第 4 步：设置环境变量 ⭐

展开 **"Environment Variables"** 部分：
- **Key**: `DEEPSEEK_API_KEY`
- **Value**: 你的 DeepSeek API Key（`sk-xxxx`）
- 点 **"Add"**

### 第 5 步：部署！

1. 点 **"Deploy"** 绿色按钮
2. 等 1-2 分钟（Vercel 比 Render 快多了）
3. 看到 🎉 Congratulations 就成功了
4. 拿到你的网址：`https://recipe-helper-cloud-xxx.vercel.app`

---

## ✅ 测试

打开你的网址：
1. 应该看到熟悉的橙红色界面
2. 输入"鸡蛋、番茄"
3. 点"生成菜谱"
4. 等 5-10 秒，菜谱出来了 = 成功！🎉

---

## 🆘 Troubleshooting

**Q: 部署失败？**
- 检查 GitHub 上 `vercel.json` 是不是在根目录（不是套了一层文件夹里）
- 检查环境变量名是不是 `DEEPSEEK_API_KEY`（大写、下划线）

**Q: 前端打开但生成失败？**
- 99% 是 API Key 没配置或填错
- Vercel Dashboard → 你的项目 → Settings → Environment Variables 检查

**Q: 想看错误日志？**
- Vercel Dashboard → 你的项目 → Functions 标签 → 看 Logs

---

## 💡 Vercel 比 Render 好在哪？

| 特性 | Render | Vercel |
|------|--------|--------|
| 免费版休眠 | 是（15分钟休眠）| 否（一直在线）|
| 国内访问速度 | 慢（要选新加坡）| 快（亚洲节点多）|
| 绑卡要求 | 部分用户必须 | 不需要 |
| 部署速度 | 3-5 分钟 | 1-2 分钟 |
| 前后端一体化 | 不行 | ✅ 完美 |

太适合你的项目了！
