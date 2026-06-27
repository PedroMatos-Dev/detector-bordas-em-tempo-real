# Detector de Bordas em Tempo Real 🎥

Meu primeiro projeto de Visão Computacional! Um programa em Python que captura o vídeo da webcam em tempo real e aplica detecção de bordas usando o algoritmo de Canny, do OpenCV.

## 🛠️ Tecnologias

- Python
- OpenCV

## ▶️ Como executar

1. Clone o repositório:
   ```bash
   git clone <URL_DO_REPOSITORIO>
   cd detector-bordas-em-tempo-real
   ```

2. Crie e ative um ambiente virtual:
   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Instale as dependências:
   ```bash
   pip install opencv-python
   ```

4. Execute o programa:
   ```bash
   python detector_bordas.py
   ```

## 🎮 Controles

- `q` — fecha o programa
- `s` — salva a imagem atual (`imagem_original.png` e `bordas_detectadas.png`)

## 📌 Como funciona

O programa captura cada frame da webcam, converte para escala de cinza, aplica um desfoque gaussiano para reduzir ruído e em seguida o algoritmo de detecção de bordas de Canny, exibindo ao mesmo tempo o vídeo original e o resultado com as bordas destacadas.

## 🚀 Próximos passos

- Ajustar os parâmetros do Canny dinamicamente (sliders)
- Salvar vídeo em vez de apenas imagens
- Testar outros métodos de detecção de bordas (Sobel, Laplaciano)
