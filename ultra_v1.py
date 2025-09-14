from machine import Pin, time_pulse_us
from time import sleep

# ======== CONFIGURAÇÕES ========
# Pinos para o sensor ultrassônico
TRIG_PIN = 33  # Saída
ECHO_PIN = 32  # Entrada

# Distância limite para considerar detecção de peça (em cm)
DISTANCIA_LIMITE = 10
SOM_VELOCIDADE_CM_POR_US = 0.0343  # cm/us

# ======== Função: Medir Distância (Sensor Ultrassônico) ========
def medir_distancia(trig, echo):
    trig.off()
    sleep(0.002)
    trig.on()
    sleep(0.00001)
    trig.off()
    LIMITE_ESPERA = 30000  # tempo máximo de espera em microsegundos
    duracao = time_pulse_us(echo, 1, LIMITE_ESPERA)
    if duracao < 0:
        return -1
    distancia = (duracao * SOM_VELOCIDADE_CM_POR_US) / 2
    return distancia

# ======== MAIN ========
def main():
    trig = Pin(TRIG_PIN, Pin.OUT)
    echo = Pin(ECHO_PIN, Pin.IN)
    contador = 0
    estado_anterior = False

    print("Iniciando teste do sensor ultrassônico...")
    sleep(2)

    while True:
        distancia = medir_distancia(trig, echo)
        if distancia < 0:
            print("Erro na leitura")
        else:
            print(f"Distância: {distancia:.2f} cm")
            # Detecta peça
            if distancia <= DISTANCIA_LIMITE and not estado_anterior:
                contador += 1
                estado_anterior = True
                print(f"Peça detectada! Contagem: {contador}")
            elif distancia > DISTANCIA_LIMITE:
                estado_anterior = False

        sleep(0.2)

# ======== Execução Principal ========
if __name__ == "__main__":
    main()

