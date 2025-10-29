import os
import uuid
from django.db import models
from django.dispatch import receiver
from django.db.models.signals import post_delete
from pacientes.models import Pacientes
from django.core.exceptions import ValidationError


class Hospital(models.Model):
    nombre = models.CharField(max_length=100)
    def __str__(self):
        return self.nombre

class Expediente(models.Model):
    paciente = models.OneToOneField(Pacientes, on_delete=models.CASCADE)
    hospref = models.OneToOneField(Hospital, on_delete=models.CASCADE, null=True, blank=True)
    idinterno = models.CharField(max_length=10 ,blank=True, null=True)
    registro = models.CharField(max_length=8, blank=True, null=True)
    f_1a_him = models.DateField(blank=True, null=True)
    dx_prenatal = models.IntegerField(blank=True, null=True)
    sintomas = models.IntegerField(blank=True, null=True)
    f_ini_sint = models.DateField(blank=True, null=True)
    edad_meses_sint = models.FloatField(blank=True, null=True)
    dx_otro_hosp = models.IntegerField(blank=True, null=True)
    fec_dx_otro_hosp = models.DateField(blank=True, null=True)
    edad_al_dx = models.FloatField(blank=True, null=True)
    fec_cam_diag = models.DateField(blank=True, null=True)
    years_seg = models.FloatField(blank=True, null=True)
    ult_rev_mod = models.DateField(blank=True, null=True)
    fec_ult_rev = models.DateField(blank=True, null=True)
    years_seg_total = models.FloatField(blank=True, null=True)
    ant_fam_msc = models.IntegerField(blank=True, null=True)
    ant_fam_sqtl = models.IntegerField(blank=True, null=True)
    sordera_cong = models.IntegerField(blank=True, null=True)
    sincope = models.IntegerField(blank=True, null=True)
    parada_card_sub = models.IntegerField(blank=True, null=True)
    sincope_des_dx = models.IntegerField(blank=True, null=True)
    n_sincope_des_dx = models.IntegerField(blank=True, null=True)
    trigger_sinc_des_diag = models.IntegerField(blank=True, null=True)
    tomaba_tx_des_diag = models.IntegerField(blank=True, null=True)

    def getExpbyPatiente(self):
        return Expediente.objects.filter(paciente=self.paciente)

    def __str__(self):
        return self.paciente.nombre

class Medicamentos(models.Model):
    expediente = models.ForeignKey(Expediente, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=100)
    nombre = models.CharField(max_length=100)
    dosis = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

def generate_unique_filename(instance, filename):
    ext = filename.split('.')[-1]
    filename = f'{uuid.uuid4()}.{ext}'
    return os.path.join('media/expedientes/electro/img/', filename)

class Electrocardiograma(models.Model):
    expediente=models.ForeignKey(Expediente, on_delete=models.CASCADE)
    edad = models.IntegerField(blank=True, null=True)
    fc = models.IntegerField(blank=True, null=True)
    qrs = models.IntegerField(blank=True, null=True)
    pr = models.IntegerField(blank=True, null=True)
    qt_dii = models.IntegerField(blank=True, null=True)
    qtc_dii = models.IntegerField(blank=True, null=True)
    tpe_v4 = models.IntegerField(blank=True, null=True)
    tpec_v4 = models.IntegerField(blank=True, null=True)
    tpecqtc = models.IntegerField(blank=True, null=True)
    t_normal = models.IntegerField(blank=True, null=True)
    st_normal = models.IntegerField(blank=True, null=True)
    qt_mas_prolong = models.IntegerField(blank=True, null=True)
    cual_deriv = models.IntegerField(blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    fecha = models.DateField(blank=True, null=True)

    def clean(self):
        if self.fc is not None and self.fc < 0:
            raise ValidationError('La frecuencia cardíaca (fc) debe ser un valor positivo.')
        if self.qrs is not None and self.qrs < 0:
            raise ValidationError('El valor de QRS debe ser un valor positivo.')

class ImagenElectrocardiograma(models.Model):
    electrocardiograma = models.ForeignKey(Electrocardiograma, related_name='imagenes', on_delete=models.CASCADE)
    imagen = models.FileField(upload_to=generate_unique_filename)

    def __str__(self):
        return f"Imagen de electrocardiograma {self.electrocardiograma.id}"

@receiver(post_delete, sender=ImagenElectrocardiograma)
def auto_delete_file_on_delete(sender, instance, **kwargs):
    if instance.imagen:
        if os.path.isfile(instance.imagen.path):
            os.remove(instance.imagen.path)


class Ecocardiograma(models.Model):
    idexpediente = models.ForeignKey(Expediente, on_delete=models.CASCADE)
    tiene_eco = models.BooleanField(default=False)
    tiene_alt_estruc = models.BooleanField(default=False)
    fevi_inicial = models.IntegerField(blank=True, null=True)
    ultima_fevi = models.IntegerField(blank=True, null=True)
    mcd = models.IntegerField(blank=True, null=True)
    mch = models.IntegerField(blank=True, null=True)
    mcr = models.IntegerField(blank=True, null=True)
    mcr_il = models.IntegerField(blank=True, null=True)
    mcr_ic = models.IntegerField(blank=True, null=True)
    mcnc = models.IntegerField(blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)

class Holter(models.Model):
    idexpedientes = models.ForeignKey(Expediente, on_delete=models.CASCADE)
    tiene_holter = models.IntegerField(blank=True, null=True)
    p_arritmias = models.IntegerField(blank=True, null=True)
    extrasistoles = models.IntegerField(blank=True, null=True)
    porc_ea = models.IntegerField(blank=True, null=True)
    ext_vent = models.IntegerField(blank=True, null=True)
    porc_ev = models.IntegerField(blank=True, null=True)
    dupl_au = models.IntegerField(blank=True, null=True)
    bigeminismo_au = models.IntegerField(blank=True, null=True)
    dupl_ven = models.IntegerField(blank=True, null=True)
    bigeminismo_ven = models.IntegerField(blank=True, null=True)
    taq_vent = models.IntegerField(blank=True, null=True)
    fibri_vent = models.IntegerField(blank=True, null=True)
    pausas_no = models.IntegerField(blank=True, null=True)
    pausas_1_5 = models.IntegerField(blank=True, null=True)
    pausas_2 = models.IntegerField(blank=True, null=True)
    pausa_m_larga = models.FloatField(blank=True, null=True)
    bav_no = models.IntegerField(blank=True, null=True)
    bav_1 = models.IntegerField(blank=True, null=True)
    bav_2g1 = models.IntegerField(blank=True, null=True)
    bav_2g2 = models.IntegerField(blank=True, null=True)
    bav_3g = models.IntegerField(blank=True, null=True)
    prueb_viskin = models.IntegerField(blank=True, null=True)
    viskin_positivo = models.IntegerField(blank=True, null=True)
    qtc_fc_min = models.IntegerField(blank=True, null=True)
    qtc_fc_prom = models.IntegerField(blank=True, null=True)
    qtc_fc_max = models.IntegerField(blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)

class Procedimientos(models.Model):
    idexpediente = models.ForeignKey(Expediente, on_delete=models.CASCADE)
    dio_desc_dai = models.IntegerField(blank=True, null=True)
    fecha_desc = models.DateField(blank=True, null=True)
    n_desc = models.IntegerField(blank=True, null=True)
    cambio_med = models.IntegerField(blank=True, null=True)
    aumento_dosis_med = models.IntegerField(blank=True, null=True)
    fecha_sig_desc = models.DateField(blank=True, null=True)
    resincronizador = models.IntegerField(blank=True, null=True)
    fec_coloc_disp = models.DateField(blank=True, null=True)
    tiempo_ent_dx_coloc = models.IntegerField(blank=True, null=True)
    rechazo_trans = models.IntegerField(blank=True, null=True)
    biopsia_mio = models.IntegerField(blank=True, null=True)
    cuantas_bio = models.IntegerField(blank=True, null=True)
    arrimias = models.IntegerField(blank=True, null=True)
    tipos_arrimia = models.IntegerField(blank=True, null=True)
    evidencia_holter = models.IntegerField(blank=True, null=True)
    tv = models.IntegerField(blank=True, null=True)
    tv_ev_holter = models.IntegerField(blank=True, null=True)
    fv = models.IntegerField(blank=True, null=True)
    fv_ev_holter = models.IntegerField(blank=True, null=True)
    fv_tv_manejo = models.IntegerField(blank=True, null=True)
    sincope = models.BooleanField(blank=True, null=True)
    evento_maligno= models.IntegerField(blank=True, null=True)
    secuelas = models.IntegerField(blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)

class Sintomas(models.Model):
    idexpediente = models.ForeignKey(Expediente, on_delete=models.CASCADE,related_name='idexpediente')
    fatiga = models.BooleanField(blank=True, null=True)
    palpitaciones = models.BooleanField(blank=True, null=True)
    dolor_prec = models.BooleanField(blank=True, null=True)
    dolor_abd = models.BooleanField(blank=True, null=True)
    disnea = models.BooleanField(blank=True, null=True)
    taquipnea = models.BooleanField(blank=True, null=True)
    diaforesis =  models.BooleanField(blank=True, null=True)
    pletora = models.BooleanField(blank=True, null=True)
    cianosis = models.BooleanField(blank=True, null=True)
    nauseas = models.BooleanField(blank=True, null=True)
    palidez = models.BooleanField(blank=True, null=True)
    parada_subita = models.BooleanField(blank=True, null=True)
    bradicardia = models.BooleanField(blank=True, null=True)
    choque_cardiog = models.BooleanField(blank=True, null=True)
    otros = models.BooleanField(blank=True, null=True)

class Diagnostico(models.Model):
    expediente = models.ForeignKey(Expediente, on_delete=models.CASCADE)
    sx_andersen_tawil = models.IntegerField(blank=True, null=True)
    sx_timothy = models.IntegerField(blank=True, null=True)
    puntuacion_schwartz = models.IntegerField(blank=True, null=True)
    qtl_tip = models.IntegerField(blank=True, null=True)
    diagnostico = models.IntegerField(blank=True, null=True)
    tipo_enf = models.IntegerField(blank=True, null=True)
    diag_conf = models.IntegerField(blank=True, null=True)
    conf_diag_ecg = models.IntegerField(blank=True, null=True)
    criterio_schwartz = models.IntegerField(blank=True, null=True)
    por_biopsia = models.IntegerField(blank=True, null=True)
    por_patologia = models.IntegerField(blank=True, null=True)
    por_hist_familiar = models.IntegerField(blank=True, null=True)
    por_mut_gen = models.IntegerField(blank=True, null=True)
    sobr_fenotipica = models.IntegerField(blank=True, null=True)
    otro_diag = models.IntegerField(blank=True, null=True)
    clase_fun_inic = models.IntegerField(blank=True, null=True)
    clase_fun_act = models.IntegerField(blank=True, null=True)
    num_hosp_cau_card = models.IntegerField(blank=True, null=True)
    trat_act = models.IntegerField(blank=True, null=True)
    trat_al_dx = models.IntegerField(blank=True, null=True)
    sincope_desp_tra = models.IntegerField(blank=True, null=True)
    sincope_dep_tx  = models.IntegerField(blank=True, null=True)
    ant_miocarditis = models.IntegerField(blank=True, null=True)
    miocarditis_conf = models.IntegerField(blank=True, null=True)
    etiologia = models.IntegerField(blank=True, null=True)
    marcapasos = models.IntegerField(blank=True, null=True)
    tipo_marcapasos = models.IntegerField(blank=True, null=True)
    tiene_dai = models.IntegerField(blank=True, null=True)
    cambio_diagnostico = models.IntegerField(blank=True, null=True)
    diagnostico_actual = models.IntegerField(blank=True, null=True)
    motivo_cambio_diag = models.IntegerField(blank=True, null=True)
    fec_cam_diag = models.DateField(blank=True, null=True)
    fecha_def = models.DateField(blank=True, null=True)
    causa_muerte = models.TextField(blank=True, null=True)
    tiempo_ent_dx_him = models.IntegerField(blank=True, null=True)
    n_autopsia = models.IntegerField(blank=True, null=True)
    fec_ult_rev = models.DateField(blank=True, null=True)
    fec_seg_tel = models.DateField(blank=True, null=True)

class PruebaEsfuerzo(models.Model):
    expediente = models.ForeignKey(Expediente, on_delete=models.CASCADE)
    desc_sintomas = models.TextField(blank=True, null=True)
    protocolo = models.IntegerField(blank=True, null=True)
    tiempo_efec_prueba = models.FloatField(blank=True, null=True)
    consumo_max_o2 = models.IntegerField(blank=True, null=True)
    mets_max_esfuerzo = models.FloatField(blank=True, null=True)
    mets_predichos = models.FloatField(blank=True, null=True)
    por_met = models.FloatField(blank=True, null=True)
    etapa_termino = models.TextField(blank=True, null=True)
    min_etapa_termino = models.IntegerField(blank=True, null=True)
    velocidad_km_hr = models.IntegerField(blank=True, null=True)
    inclinacion = models.FloatField(blank=True, null=True)
    fcmp_max_pred = models.IntegerField(blank=True, null=True)
    fcmp_max_alc = models.IntegerField(blank=True, null=True)
    porc_max_a = models.IntegerField(blank=True, null=True)
    motivo_suspencion = models.TextField(blank=True, null=True)
    arrimitmias = models.IntegerField(blank=True, null=True)
    arrimitmias_presentes = models.TextField(blank=True, null=True)

class EstEF(models.Model):
    expediente = models.ForeignKey(Expediente, on_delete=models.CASCADE)
    tiene_eef  = models.IntegerField(blank=True, null=True)
    motivo_eef = models.TextField(blank=True, null=True)
    resultado = models.TextField(blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)

class Prediccionmsc(models.Model):
    fecha = models.DateField(auto_created=True, blank=True, null=True)
    edad = models.IntegerField(blank=True, null=True)
    fc = models.IntegerField()
    qtc = models.IntegerField()
    brugada = models.BooleanField(default=False)
    av = models.BooleanField(default=False)
    sincope = models.BooleanField(default=False)
    ejercicio = models.BooleanField(default=False)
    sobresalto = models.BooleanField(default=False)
    aupulso = models.BooleanField(default=False)
    reanimacion = models.BooleanField(default=False)
    arritmia = models.BooleanField(default=False)
    histofammsc = models.BooleanField(default=False)
    historiamsc = models.BooleanField(default=False)
    histenfmsc = models.BooleanField(default=False)
    enfms = models.BooleanField(default=False)
    mutacion = models.BooleanField(default=False)
    riskecg = models.DecimalField(max_digits=30, decimal_places=20)
    diagnostico = models.DecimalField(max_digits=30, decimal_places=20)
    expediente = models.ForeignKey(Expediente, on_delete=models.CASCADE)

    def __str__(self):
        return self.fc