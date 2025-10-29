#importar bibliotecas
import numpy as np
import skfuzzy as fuzz
import skfuzzy.control as ctrl
#Universo del discurso
# Frecuencia cardiaca en niños de 15 a 18 años
frecar = ctrl.Antecedent(np.arange(40, 150, 1), 'frecar')
# Valores de QTc en frecuencia cardiaca
qtchild = ctrl.Antecedent(np.arange(200, 600, 1), 'qtc')
#valores de patrón de brugada
brugada = ctrl.Antecedent(np.arange(0, 1.1, 0.1), 'brugada')
#valores asociados a arritmia ventricular
av = ctrl.Antecedent(np.arange(0, 1.1, 0.1), 'av')
#Frecuencia cardiaca 'Función de pertenencia trapezoidal' valores asociados a bradicardia
frecar['bradicardia'] = fuzz.trapmf(frecar.universe, [40, 40, 58, 65])
#Fecuencia cardiaca valores normales en el modelo de niños de 18 meses
frecar['normal'] = fuzz.trapmf(frecar.universe, [58, 65, 83, 92])
#Frecuencia cardiaca 'Función de pertenencia trapezoidal' valores asociados a taquicardia
frecar['taquicardia'] = fuzz.trapmf(frecar.universe, [83, 92, 150, 150])

#Valores asociados a QT corregido.
# Valores asociados a QT Corto. Función trapezoidal
qtchild['corto'] = fuzz.trapmf(qtchild.universe, [200, 200, 330, 370])
# Valores asociados a QT Normal. Función trapezoidal
qtchild['normal']  = fuzz.trapmf(qtchild.universe, [330, 370, 450, 470])
# Valores asocidados a QT Largo función trapezoidal
qtchild['largo'] = fuzz.trapmf(qtchild.universe, [450, 480, 600, 600])

#Valores asociados a síndrome de brugada
#Valores binarios 'si' y 'No' Función singletón.
rbrugada = ['no','si']
brugada.automf(names=rbrugada)
brugada['si'].view()

#Valores asociados a Arritmia ventricular o Fibrilación Ventricular
#Valores binarios 'si' y 'No' Función singletón.
rav = ['no','si']
av.automf(names=rav)
av['si'].view()
#Consecuente
#Muerte súbita cardiaca valores asociados  a riesgo de MSC de 0 a 100
msc = ctrl.Consequent(np.arange(0, 101, 1), 'mscrisk')

#Riezgo alto, medio bajo
riezgo = ['bajo','medio','alto']
msc.automf(names=riezgo)

rule0	= ctrl.Rule(av['si'] & brugada['si'] &	qtchild['corto'] & frecar['bradicardia'] , msc['alto'])
rule1	= ctrl.Rule(av['si'] & brugada['si'] &	qtchild['corto'] & frecar['normal'] , msc['alto'])
rule2	= ctrl.Rule(av['si'] & brugada['si'] &	qtchild['corto'] & frecar['taquicardia'] , msc['alto'])
rule3	= ctrl.Rule(av['si'] & brugada['si'] &	qtchild['normal'] & frecar['bradicardia'] , msc['alto'])
rule4	= ctrl.Rule(av['si'] & brugada['si'] &	qtchild['normal'] & frecar['normal'] , msc['alto'])
rule5	= ctrl.Rule(av['si'] & brugada['si'] &	qtchild['normal'] & frecar['taquicardia'] , msc['alto'])
rule6	= ctrl.Rule(av['si'] & brugada['si'] &	qtchild['largo'] & frecar['bradicardia'] , msc['alto'])
rule7	= ctrl.Rule(av['si'] & brugada['si'] &	qtchild['largo'] & frecar['normal'] , msc['alto'])
rule8	= ctrl.Rule(av['si'] & brugada['si'] &	qtchild['largo'] & frecar['taquicardia'] , msc['alto'])
rule9	= ctrl.Rule(av['si'] & brugada['no'] &	qtchild['corto'] & frecar['bradicardia'] , msc['alto'])
rule10	= ctrl.Rule(av['si'] & brugada['no'] &	qtchild['corto'] & frecar['normal'] , msc['alto'])
rule11	= ctrl.Rule(av['si'] & brugada['no'] &	qtchild['corto'] & frecar['taquicardia'] , msc['alto'])
rule12	= ctrl.Rule(av['si'] & brugada['no'] &	qtchild['normal'] & frecar['bradicardia'] , msc['alto'])
rule13	= ctrl.Rule(av['si'] & brugada['no'] &	qtchild['normal'] & frecar['normal'] , msc['alto'])
rule14	= ctrl.Rule(av['si'] & brugada['no'] &	qtchild['normal'] & frecar['taquicardia'] , msc['alto'])
rule15	= ctrl.Rule(av['si'] & brugada['no'] &	qtchild['largo'] & frecar['bradicardia'] , msc['alto'])
rule16	= ctrl.Rule(av['si'] & brugada['no'] &	qtchild['largo'] & frecar['normal'] , msc['alto'])
rule17	= ctrl.Rule(av['si'] & brugada['no'] &	qtchild['largo'] & frecar['taquicardia'] , msc['alto'])
rule18	= ctrl.Rule(av['no'] & brugada['si'] &	qtchild['corto'] & frecar['bradicardia'] , msc['alto'])
rule19	= ctrl.Rule(av['no'] & brugada['si'] &	qtchild['corto'] & frecar['normal'] , msc['alto'])
rule20	= ctrl.Rule(av['no'] & brugada['si'] &	qtchild['corto'] & frecar['taquicardia'] , msc['alto'])
rule21	= ctrl.Rule(av['no'] & brugada['si'] &	qtchild['normal'] & frecar['bradicardia'] , msc['alto'])
rule22	= ctrl.Rule(av['no'] & brugada['si'] &	qtchild['normal'] & frecar['normal'] , msc['alto'])
rule23	= ctrl.Rule(av['no'] & brugada['si'] &	qtchild['normal'] & frecar['taquicardia'] , msc['alto'])
rule24	= ctrl.Rule(av['no'] & brugada['si'] &	qtchild['largo'] & frecar['bradicardia'] , msc['alto'])
rule25	= ctrl.Rule(av['no'] & brugada['si'] &	qtchild['largo'] & frecar['normal'] , msc['alto'])
rule26	= ctrl.Rule(av['no'] & brugada['si'] &	qtchild['largo'] & frecar['taquicardia'] , msc['alto'])
rule27	= ctrl.Rule(av['no'] & brugada['no'] &	qtchild['corto'] & frecar['bradicardia'] , msc['alto'])
rule28	= ctrl.Rule(av['no'] & brugada['no'] &	qtchild['corto'] & frecar['normal'] , msc['alto'])
rule29	= ctrl.Rule(av['no'] & brugada['no'] &	qtchild['corto'] & frecar['taquicardia'] , msc['alto'])
rule30	= ctrl.Rule(av['no'] & brugada['no'] &	qtchild['normal'] & frecar['bradicardia'] , msc['medio'])
rule31	= ctrl.Rule(av['no'] & brugada['no'] &	qtchild['normal'] & frecar['normal'] , msc['bajo'])
rule32	= ctrl.Rule(av['no'] & brugada['no'] &	qtchild['normal'] & frecar['taquicardia'] , msc['medio'])
rule33	= ctrl.Rule(av['no'] & brugada['no'] &	qtchild['largo'] & frecar['bradicardia'] , msc['alto'])
rule34	= ctrl.Rule(av['no'] & brugada['no'] &	qtchild['largo'] & frecar['normal'] , msc['alto'])
rule35  = ctrl.Rule(av['no'] & brugada['no'] & qtchild['largo'] & frecar['taquicardia'], msc['alto'])

system = ctrl.ControlSystem(rules=[rule0, rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9, rule10, rule11, rule12, rule13, rule14, rule15, rule16, rule17, rule18, rule19, rule20, rule21, rule22, rule23, rule24, rule25, rule26, rule27, rule28, rule29, rule30, rule31, rule32, rule33, rule34, rule35])

prediccion = ctrl.ControlSystemSimulation(system)

prediccion.input['frecar']=95
prediccion.input['qtc'] = 224
prediccion.input['av'] = 1
prediccion.input['brugada'] = 1

prediccion.compute()

#Guardar modelo entrenado
import joblib
filename = 'modelos/model_15a.model'
joblib.dump(prediccion, filename)