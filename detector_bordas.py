import cv2

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Erro ao abrir a webcam.")
    exit()

while True:
    ret, frame = camera.read()
    if not ret:
        print("Erro ao capturar o frame da webcam.")
        break

    # Converte a imagem para escala de cinza
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Aplica um desfoque gaussiano para reduzir o ruído
    cv2.GaussianBlur(gray_frame, (5, 5), 0)  

    # Aplica o detector de bordas Canny
    edges = cv2.Canny(gray_frame, 50, 100)

    # Exibe a imagem original e a imagem com bordas
    cv2.imshow('Imagem Original', frame)
    cv2.imshow('Bordas Detectadas', edges)

    tecla = cv2.waitKey(1) & 0xFF

    # Sai do loop se a tecla 'q' for pressionada
    if tecla == ord('q'):
        break
    elif tecla == ord('s'):
        # Salva a imagem original e com bordas detectadas
        cv2.imwrite('imagem_original.png', frame)
        print("Imagem original salva como 'imagem_original.png'.")
        cv2.imwrite('bordas_detectadas.png', edges)
        print("Imagem com bordas detectadas salva como 'bordas_detectadas.png'.")

# Libera a câmera e fecha as janelas
camera.release()
cv2.destroyAllWindows()