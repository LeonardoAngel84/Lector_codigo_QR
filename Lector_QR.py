import cv2 

def leer_qr_webcam(): 
    # 1. Iniciar la captura de video (0 es la cámara integrada) 
    cap = cv2.VideoCapture(0) 
    detector = cv2.QRCodeDetector() 

    print("Buscando QR... Presiona 'q' para salir.") 

    while True:  
        # 2. Capturar frame por frame 
        ret, frame = cap.read() 
        if not ret: 
            break  
    
        # 3. Intentar detectar el QR en el frame actual   
        data, bbox, _ = detector.detectAndDecode(frame) 

        # 4. Si encuentra algo, lo muestra y detiene el bucle  
        if data: 
            print(f"¡Código detectado!: {data}") 
            break  

        # 5. (Opcional) Mostrar la cámara en una ventana 
        cv2.imshow("Escaneando QR (Presiona Q para cerrar)", frame) 

        # Detener si el usuario presiona la tecla 'q' 
        if cv2.waitKey(1) & 0xFF == ord('q'):  
            break 

    # 6. Liberar la cámara y cerrar ventanas 
    cap.release() 
    cv2.destroyAllWindows() 

# Ejecutar la función 
leer_qr_webcam()