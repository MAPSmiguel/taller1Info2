import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks

class BioSignal():
    def __init__(self):
        self.__datos = []
        self.__frecuencia = 0
        self.__tipo = ''

    def setDatos(self,datos):
        self.__datos = datos
    def setFrecuencia(self, frecuencia):
        self.__frecuencia = frecuencia
    def setTipo(self,tipo):
        self.__tipo = tipo
    def getDatos(self):
        return self.__datos
    def getFrecuencia(self):
        return self.__frecuencia
    def getTipo(self):
        return self.__tipo
    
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
        # Aquí trabaja Juli. Se necesita crear un gráfico de las señales
        pass


def generarEMG():
    #Aquí trabaja Juli. Generar una señal ECG aleatoria. Recordar que la señal es un objeto Biosignal, entonces, utilizar sus atributos
    pass

def generarECG():
    #Aquí trabaja Juli. Generar una señal EMG aleatoria.Recordar que la señal es un objeto Biosignal, entonces, utilizar sus atributos
    pass

def main():
    runner = ExperimentRunner()
    señal1 = generarECG()
    señal2 = generarEMG()

    runner.generarGrafico(señal1, 'Electriocardiograma')
    runner.generarGrafico(señal2, 'Electromiograma')



if __name__ == '__main__':
    main()