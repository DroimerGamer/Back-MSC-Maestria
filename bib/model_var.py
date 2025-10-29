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

    riezgo = ['bajo','medio','alto']
    riskecg.automf(names=riezgo)

    #sincope
    resp = ['no','si']
    sincope.automf(names=resp)
    #ausencia pulso
    ausenciapulso.automf(names=resp)
    #reanimación
    reanimacion.automf(names=resp)
    #taquicardia
    arritmia.automf(names=resp)
    #historia fam muerte súbita
    historiamsc.automf(names=resp)
    #historia fam de enf asoc msc
    historiaenf.automf(names=resp)
    #enf causantes de msc
    diagenf.automf(names=resp)
    #sincope ejercicio
    actifisica.automf(names=resp)
    #evento de sobresalto
    eventosobresalto.automf(names = resp)
    #mutacion genetica
    mgenetica.automf(names = resp)
    #historia personal de msc
    historialpmsc.automf(names = resp)

    diagnostico['poco probable'] = fuzz.trapmf(diagnostico.universe, [0, 0, 40, 50])
    diagnostico['probable'] = fuzz.trapmf(diagnostico.universe, [40,45, 55, 60])
    diagnostico['definitivo'] = fuzz.trapmf(diagnostico.universe, [50, 60, 100, 100])

    #reglas
    rule0 = ctrl.Rule(riskecg['alto'] & sincope['si'], diagnostico['definitivo'])
    rule1 = ctrl.Rule(riskecg['medio'] & sincope['si'] & (ausenciapulso['si'] | reanimacion['si'] | arritmia['si'] | historiamsc['si'] | historiaenf['si'] | diagenf['si'] | actifisica['si'] | eventosobresalto['si'] | mgenetica['si'] | historialpmsc['si']) , diagnostico['probable'])
    rule2 = ctrl.Rule(riskecg['bajo'] & sincope['no'] & (ausenciapulso['no'] & reanimacion['no'] & arritmia['no'] & historiamsc['no'] & historiaenf['no'] & diagenf['no'] & actifisica['no'] & eventosobresalto['no'] & mgenetica['no'] & historialpmsc['no']) , diagnostico['poco probable'])

    system = ctrl.ControlSystem(rules=[rule0,rule1,rule2])
    prediccion = ctrl.ControlSystemSimulation(system)