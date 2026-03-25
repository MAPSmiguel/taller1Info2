import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks

class BioSignal():
    def __init__(self):
        self.__datos = []
        self.__frecuencia = 0
        self.__tipo = ''
        self.__tiempo = 0

    def setDatos(self,datos):
        self.__datos = datos
    def setFrecuencia(self, frecuencia):
        self.__frecuencia = frecuencia
    def setTipo(self,tipo):
        self.__tipo = tipo
    def setTiempo(self,tiempo):
        self.__tiempo = tiempo
    def getDatos(self):
        return self.__datos
    def getFrecuencia(self):
        return self.__frecuencia
    def getTipo(self):
        return self.__tipo
    def getTiempo(self):
        return self.__tiempo
    
class Processor():
    def process(self,señal): #Esta clase solo es genérica para los demás Processsors.
        pass

class DetectarPicos(Processor):
    def process(self, señal):
        #Encontrar los picos de la señal
        pass

class RitmoCardiaco(Processor):
    def process(self, señal):
        #Calcular el ritmo cardiaco
        pass

class CalcularRMS(Processor):
    def process(self,señal):
        #Calcular el RMS
        pass

class Pipeline():
    def __init__(self):
        self.__procesadores = []
    
    def setProceso(self, procesador):
        self.__procesadores.append(procesador)
    
    def ejecutarPipeline(self, señal):
        señal = señal
        for procesador in self.__procesadores:
            señal = procesador.process(señal)
        return señal
    
class ExperimentRunner():
    def __init__(self):
        self.__resultados = []
    
    def ejecutarExperimento(self, señal, pipeline, nombre):
        resultado = pipeline.ejecutarPipeline(señal)

        self.__resultados.append({'nombre': nombre, 'tipo de señal': señal.getTipo(),'resultado':resultado })

    def generarGrafico(self, señal, nombre):
        plt.style.use('seaborn-v0_8')
        plt.figure(figsize=(12, 4))

        # reducir puntos
        color = "red" if señal.getTipo() == "ECG" else "blue" #Para que se vea mas colorido
        t = señal.getTiempo()[::10]
        data = señal.getDatos()[::10]
        plt.plot(t, data, label=señal.getTipo(), linewidth=1.5, color=color)
        plt.title(f"{nombre} ({señal.getTipo()})") #Que el tituulo de la grafica sea segun el tipo de señal
        plt.xlabel("Tiempo (s)")
        plt.ylabel("Amplitud")
        plt.grid(True)#Agrega la cuadricula a la grafica
        plt.tight_layout()
        plt.show()


def generarEMG():
    # Generar una señal ECG aleatoria. Recordar que la señal es un objeto Biosignal, entonces, utilizar sus atributos
    señal=BioSignal()
    señal.setFrecuencia(1000)
    fs = señal.getFrecuencia()

    t = np.arange(0, 10, 1/fs)
    señal.setTiempo(t)
    data = np.zeros(len(t))

    for i in range(5):
        inicio = np.random.randint(0, len(t)-1000)
        
        segmento = 2*np.sin(2*np.pi*20*t[:1000])
        ventana = np.hanning(1000)  # forma suave
        
        data[inicio:inicio+1000] = segmento * ventana
    señal.setTipo("EMG")
    señal.setDatos(data)
    return señal



def generarECG():
    #Aquí trabaja Juli. Generar una señal EMG aleatoria.Recordar que la señal es un objeto Biosignal, entonces, utilizar sus atributos
    señal=BioSignal()
    señal.setFrecuencia(1000)
    fs = señal.getFrecuencia()

    t = np.arange(0, 10, 1/fs)
    señal.setTiempo(t)

    data=0.1*np.sin(2*np.pi*1.2*t) + 0.1*np.random.random(t.size)
    data[::int(fs*0.8)] += 0.
    señal.setTipo("ECG")
    señal.setDatos(data)
    return señal


def main():
    runner = ExperimentRunner()
    señal1 = generarECG()
    señal2 = generarEMG()

    runner.generarGrafico(señal1, 'Electriocardiograma')
    runner.generarGrafico(señal2, 'Electromiograma')



if __name__ == '__main__':
    main()
