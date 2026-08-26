# OCR API

简单的图片文字识别API。

## 快速开始

**本地运行：**

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Docker运行：**

```bash
docker build -t ocr-api .
docker run -p 8000:8000 ocr-api
```

**Docker Compose：**

```bash
docker compose up -d
```

**修改端口（Docker）：**

创建 `.env` 文件：

```bash
echo "PORT=9000" > .env
docker compose up -d
```

或直接命令行指定：

```bash
PORT=9000 docker compose up -d
```

## API文档

启动后访问：http://localhost:8000/docs

## 使用示例

```bash
curl -X POST http://localhost:8000/v1/ocr \
  -F "file=@test.jpg"
```

**响应：**

```json
{
  "success": true,
  "text": "识别出的文字",
  "confidence": 0.95,
  "processing_time": 0.23
}
```

## 支持格式

- JPEG
- PNG
- TIFF
- BMP

文件大小限制：20MB

## 致谢

本项目基于 [RapidAI/RapidOCR](https://github.com/RapidAI/RapidOCR) 构建。
