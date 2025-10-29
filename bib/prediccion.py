import numpy as np
import matplotlib.pyplot as plt
import skfuzzy as fuzz
import skfuzzy.control as ctrl

class Prediccion:
    #Universo del discurso
    # Antecedente
    # Diagnostico por datos de ecg
    riskecg = ctrl.Antecedent(np.arange(0, 101, 1), 'riskecg')
    # Sincope
    sincope = ctrl.Antecedent(np.arange(0, 1.1, 0.1), 'sincope')
    # Ausencia de pulso
    ausenciapulso = ctrl.Antecedent(np.arange(0, 1.1, 1), 'ausenciapulso')
    # Reanimación
    reanimacion = ctrl.Antecedent(np.arange(0, 1.1, 1), 'reanimacion')
    # Taquicardia o Arritmia
    arritmia = ctrl.Antecedent(np.arange(0, 1.1, 1), 'arritmia')
    # Historía familiar de MSC
    historiamsc = ctrl.Antecedent(np.arange(0, 1.1, 1), 'historiamsc')
    # Historia familiar de enfermedades causantes de MSC
    historiaenf = ctrl.Antecedent(np.arange(0, 1.1, 1), 'historiaenf')
    # Diagnostico de enfermedades causantes de MSC
    diagenf = ctrl.Antecedent(np.arange(0, 1.1, 1), 'diagenf')
    # Sincope ocurrió mientras realizaba ejercicio o actividad física
    actifisica = ctrl.Antecedent(np.arange(0, 1.1, 1), 'actifisica')
    # Evento de estres o sobresalto
    eventosobresalto = ctrl.Antecedent(np.arange(0, 1.1, 1), 'eventosobresalto')
    # Es portador de una mutación genética patogénica
    mgenetica = ctrl.Antecedent(np.arange(0, 1.1, 1), 'mgenetica')
    #  historia personal de muerte subita previa
    historialpmsc = ctrl.Antecedent(np.arange(0, 1.1, 1), 'historialpmsc')
    # Consecuente
    diagnostico = ctrl.Consequent(np.arange(0, 101, 1), 'diagnostico')
    #reglas
    # reglas
    system = ''
    prediccion = ''


    def __init__(self):
        riezgo = ['bajo', 'medio', 'alto']
        self.riskecg.automf(names=riezgo)

        #sincope
        resp = ['no','si']
        self.sincope.automf(names=resp)
        #ausencia pulso
        self.ausenciapulso.automf(names=resp)
        #reanimación
        self.reanimacion.automf(names=resp)
        #taquicardia
        self.arritmia.automf(names=resp)
        #historia fam muerte súbita
        self.historiamsc.automf(names=resp)
        #historia fam de enf asoc msc
        self.historiaenf.automf(names=resp)
        #enf causantes de msc
        self.diagenf.automf(names=resp)
        #sincope ejercicio
        self.actifisica.automf(names=resp)
        #evento de sobresalto
        self.eventosobresalto.automf(names = resp)
        #mutacion genetica
        self.mgenetica.automf(names = resp)
        #historia personal de msc
        self.historialpmsc.automf(names = resp)
        #diagnostico
        self.diagnostico['poco probable'] = fuzz.trapmf(self.diagnostico.universe, [0, 0, 40, 50])
        self.diagnostico['probable'] = fuzz.trapmf(self.diagnostico.universe, [40, 45, 55, 60])
        self.diagnostico['definitivo'] = fuzz.trapmf(self.diagnostico.universe, [50, 60, 100, 100])

        rule0 = ctrl.Rule(self.riskecg['alto'] & self.sincope['si'], self.diagnostico['definitivo'])
        rule1 = ctrl.Rule(self.riskecg['medio'] & self.sincope['si'] & (
                self.ausenciapulso['si'] | self.reanimacion['si'] | self.arritmia['si'] | self.historiamsc['si'] |
                self.historiaenf['si'] |
                self.diagenf['si'] | self.actifisica['si'] | self.eventosobresalto['si'] | self.mgenetica['si'] |
                self.historialpmsc['si']),
                          self.diagnostico['probable'])
        rule2 = ctrl.Rule(self.riskecg['bajo'] & self.sincope['no'] & (
                self.ausenciapulso['no'] & self.reanimacion['no'] & self.arritmia['no'] & self.historiamsc['no'] &
                self.historiaenf['no'] &
                self.diagenf['no'] & self.actifisica['no'] & self.eventosobresalto['no'] & self.mgenetica['no'] &
                self.historialpmsc['no']),
                          self.diagnostico['poco probable'])
        rule3 = ctrl.Rule(
            self.riskecg['medio'] & self.sincope['no'] & self.actifisica['no'] & self.eventosobresalto['no'] & (
                    self.arritmia['si'] | self.historiamsc['si'] | self.historiaenf['si'] | self.diagenf['si'] |
                    self.actifisica['si'] | self.eventosobresalto['si'] | self.mgenetica['si'] | self.historialpmsc[
                        'si']), self.diagnostico['probable'])

        rule4 = ctrl.Rule(self.riskecg['bajo'] & self.sincope['si'] & (
                self.ausenciapulso['si'] | self.reanimacion['si'] | self.arritmia['si'] | self.historiamsc['si'] |
                self.historiaenf['si'] | self.diagenf['si'] | self.actifisica['si'] | self.eventosobresalto['si'] |
                self.mgenetica['si'] | self.historialpmsc['si']), self.diagnostico['probable'])
        rule5 = ctrl.Rule(
            self.riskecg['bajo'] & self.sincope['no'] & self.actifisica['no'] & self.eventosobresalto['no'] &
            self.arritmia['no'] & self.historiamsc['no'] & self.historiaenf['no'] & self.diagenf['no'] &
            self.actifisica['no'] & self.eventosobresalto['no'] & self.mgenetica['no'] & self.historialpmsc['no'],
            self.diagnostico['poco probable'])

        rule6 = ctrl.Rule(
            self.riskecg['medio'] & self.sincope['no'] & self.actifisica['no'] & self.eventosobresalto['no'] &
            self.arritmia['no'] & self.historiamsc['no'] & self.historiaenf['no'] & self.diagenf['no'] &
            self.actifisica['no'] & self.eventosobresalto['no'] & self.mgenetica['no'] & self.historialpmsc['no'],
            self.diagnostico['probable'])

        rule7 = ctrl.Rule(
            self.riskecg['alto'] & self.sincope['no'] & self.actifisica['no'] & self.eventosobresalto['no'] &
            self.arritmia['no'] & self.historiamsc['no'] & self.historiaenf['no'] & self.diagenf['no'] &
            self.actifisica['no'] & self.eventosobresalto['no'] & self.mgenetica['no'] & self.historialpmsc['no'],
            self.diagnostico['probable'])

        self.system = ctrl.ControlSystem(rules=[rule0,rule1, rule2, rule3, rule4, rule5, rule6, rule7])
        self.prediccion = ctrl.ControlSystemSimulation(self.system)

    def setRiskEcg(self, riskecg):
        self.prediccion.input['riskecg'] = riskecg

    def setSincope(self,sincope):
        self.prediccion.input['sincope'] = sincope

    def setAusenciaPulso(self, ausenciapulso):
        self.prediccion.input['ausenciapulso'] = ausenciapulso

    def setReanimacion(self, reanimacion):
        self.prediccion.input['reanimacion'] = reanimacion

    def setArritmia(self, arritmia):
        self.prediccion.input['arritmia'] = arritmia

    def setHistoriaFamMsc(self,historiafammsc):
        self.prediccion.input['historiamsc'] = historiafammsc

    def setHistoriaEnf(self,historiaenf):
        self.prediccion.input['historiaenf'] = historiaenf

    def setDiagEnfAsoc(self,diagenfasoc):
        self.prediccion.input['diagenf'] = diagenfasoc

    def setActividadFisica(self, actfisica):
        self.prediccion.input['actifisica'] = actfisica

    def setEventoSobresaldo(self, evento):
        self.prediccion.input['eventosobresalto'] = evento

    def setMGenetica(self, mgenetica):
        self.prediccion.input['mgenetica'] = mgenetica

    def setHistorialPMsc(self, historialpmsc):
        self.prediccion.input['historialpmsc'] = historialpmsc

    def diagMsc(self):
        self.prediccion.compute()
        return self.prediccion.output['diagnostico']

    def getPrediccion(self):
        return self.prediccion

    def getDiagnostico(self):
        return self.diagnostico