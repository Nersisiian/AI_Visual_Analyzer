# AI Visual Analyzer

![Demo GIF](assets/demo_gif/demo.gif)

## О проекте
AI Visual Analyzer — мощная система для детекции объектов, жестов, людей и эмоций в реальном времени. Может использоваться для анализа видео, live-stream с камеры или проверки мошеннических карт и транзакций.

## Стек технологий
- Python 3.11
- OpenCV
- PyTorch + YOLOv8
- MediaPipe
- Streamlit / Gradio (опционально)
- Docker + docker-compose

## Установка через Docker
```bash
git clone <repo_url>
cd AI_Visual_Analyzer/docker
docker-compose up --build