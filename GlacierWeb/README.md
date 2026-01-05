# GlacierWeb - 冰川科普知识平台

一个专业的冰川科普教育网站，采用现代化的前后端分离架构，提供全面的冰川知识科普服务。

## 🌟 项目特色

- **专业科普内容** - 涵盖冰川分类、地貌特征、自然灾害等全方位知识
- **现代化技术栈** - Vue 3 + Vuetify 前端，Flask 后端
- **响应式设计** - 适配各种设备，提供优质的用户体验
- **丰富的多媒体资源** - 包含大量高质量冰川图片资源
- **模块化架构** - 清晰的代码结构，易于维护和扩展

## 📋 项目功能

### 核心模块
- **首页** - 网站概览和导航入口
- **冰川分类** - 按形态（大陆冰川、山岳冰川等）和温度（海洋性/大陆性）分类展示
- **冰川地貌** - 冰蚀地貌、冰碛地貌、冰面地貌详细解析
- **冰川灾害** - 冰湖溃决洪水、冰川崩塌、冰川泥石流等自然灾害科普
- **中国著名冰川** - 中国境内重要冰川的地理分布和特征介绍

### 技术特性
- RESTful API 设计，前后端完全分离
- 跨域请求支持，确保前后端通信顺畅
- 图片资源统一管理，支持动态加载
- 响应式UI设计，适配移动端和桌面端

## 🏗️ 项目结构

```
GlacierWeb/
├── backend/              # Flask后端
│   ├── app.py           # Flask应用主文件
│   └── requirements.txt  # Python依赖
├── frontend/            # Vue前端
│   ├── public/          # 静态文件
│   ├── src/             # 源代码
│   │   ├── views/       # 页面组件
│   │   ├── router/      # 路由配置
│   │   ├── plugins/     # 插件配置
│   │   └── App.vue      # 根组件
│   ├── package.json     # Node依赖
│   └── vue.config.js    # Vue配置
├── images/              # 图片资源
└── README.md           # 项目说明
```

## 功能模块

1. **首页** - 网站介绍和导航
2. **冰川分类** - 按形态、温度等分类展示
3. **冰川地貌** - 冰蚀地貌、冰碛地貌、冰面地貌
4. **冰川灾害** - 各种冰川相关自然灾害
5. **中国著名冰川** - 中国境内的著名冰川介绍

## 安装和运行

### 后端（Flask）

1. 进入后端目录：
```bash
cd backend
```

2. 安装Python依赖：
```bash
pip install -r requirements.txt
```

3. 运行Flask服务器：
```bash
python app.py
```

后端将在 http://localhost:5000 运行

### 前端（Vue）

1. 进入前端目录：
```bash
cd frontend
```

2. 安装Node依赖：
```bash
npm install
```

3. 运行开发服务器：
```bash
npm run serve
```

前端将在 http://localhost:8080 运行

## 技术栈

- **前端**: Vue 3, Vuetify 3, Vue Router, Axios
- **后端**: Flask, Flask-CORS
- **图片资源**: 存储在images目录下，通过Flask API提供

## API接口

- `GET /api/classification` - 获取冰川分类数据
- `GET /api/landform` - 获取冰川地貌数据
- `GET /api/disasters` - 获取冰川灾害数据
- `GET /api/chinese-glaciers` - 获取中国著名冰川数据
- `GET /api/images/<category>/<filename>` - 获取图片资源

## 注意事项

1. 确保Python 3.7+和Node.js 14+已安装
2. 图片文件已放置在images目录下，确保路径正确
3. 前端开发服务器已配置代理，将/api请求转发到后端