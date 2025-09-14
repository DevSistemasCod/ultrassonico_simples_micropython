from machine import Pin, time_pulse_us
from time import sleep

# ======== CONFIGURAÇÕES ========
TRIG_PIN = 33  # Saída do sensor ultrassônico
ECHO_PIN = 32  # Entrada do sensor ultrassônico
LED_PIN = 2    # LED da ESP32

DISTANCIA_LIMITE = 10       # cm
SOM_VELOCIDADE_CM_POR_US = 0.0343  # cm/us

# ======== Função: Medir Distância ========
def medir_distancia(trig, echo):
    trig.off()
    sleep(0.002)
    trig.on()
    sleep(0.00001)
    trig.off()
    LIMITE_ESPERA = 30000  # microsegundos
    duracao = time_pulse_us(echo, 1, LIMITE_ESPERA)
    if duracao < 0:
        return -1
    distancia = (duracao * SOM_VELOCIDADE_CM_POR_US) / 2
    return distancia

# ======== MAIN ========
def main():
    trig = Pin(TRIG_PIN, Pin.OUT)
    echo = Pin(ECHO_PIN, Pin.IN)
    led = Pin(LED_PIN, Pin.OUT)
    
    contador = 0
    estado_anterior = False

    print("Iniciando teste do sensor ultrassônico com LED...")
    sleep(2)

    while True:
        distancia = medir_distancia(trig, echo)
        if distancia < 0:
            print("Erro na leitura")
        else:
            print(f"Distância: {distancia:.2f} cm")
            # Detecta peça
            if distancia <= DISTANCIA_LIMITE and not estado_anterior:
                contador = contador + 1
                estado_anterior = True
                print(f"Peça detectada! Contagem: {contador}")
                # Pisca o LED rapidamente
                led.on()
                sleep(0.1)
                led.off()
            elif distancia > DISTANCIA_LIMITE:
                estado_anterior = False

        sleep(0.2)

# ======== Execução Principal ========
if __name__ == "__main__":
    main()

