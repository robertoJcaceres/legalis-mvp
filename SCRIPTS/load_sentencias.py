from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["jurisprudencia"]
collection = db["sentencias"]

documento = {
    "expediente": "12-2013",
    "fecha_sentencia": "2013-03-05",
    "organo": "Corte de Constitucionalidad",
    "tipo_proceso": "Amparo en Única Instancia",
    "materia": "Tributario",
    "acto_reclamado": [
        "Tributario -Declaratoria sin lugar de casación",
        "Tributario -Declaratoria con lugar de recurso de ampliación y/o aclaración"
    ],
    "antecedente": "Tributario -Proceso contencioso administrativo tributario",
    "sentido": [
        "Sin Lugar -Pretensión de instancia revisora",
        "Sin Lugar -Ausencia de agravio"
    ],
    "autoridad_impugnada": "Corte Suprema de Justicia Cámara Civil",
    "tema_subyacente": "",
    "postulante": "Superintendencia de Administración Tributaria por medio de su Mandatario Especial Judicial con Representación, Fredy Orlando Monroy Batres",
    "terceros_interesados": [
        "Procuraduría General de la Nación",
        "Distribuciones Globales, Sociedad Anónima"
    ],
    "criterios_reiterados": True,
    "source": {
        "url_pdf": "https://jurisprudencia.cc.gob.gt/Sentencias/824752.12-2013.pdf"
    },
    "texto_completo": """Expediente 12-2013 1 
 
AMPARO EN ÚNICA INSTANCIA 
 
EXPEDIENTE 12-2013  
CORTE DE CONSTITUCIONALIDAD, EN CALIDAD DE TRIBUNAL 
EXTRAORDINARIO DE AMPARO: Guatemala, cinco de marzo de dos mil catorce. 
Se tiene a la vista para dictar sentencia, la acción constitucional de amparo en 
única instancia promovida por la Superintendencia de Administración Tributaria por medio 
de su Mandatario Especial Judicial con Representación, Fredy Orlando Monroy Batres, 
contra la Corte Suprema de Justicia, Cámara Civil. La postulante actuó con el auxilio d el 
Abogado, Fredy Orlando Monroy Batres. Es ponente en este caso la Magistrada Vocal II, 
Gloria Patricia Porras Escobar, quien expresa el parecer de este Tribunal. 
ANTECEDENTES 
I. EL AMPARO  
A) Interposición y autoridad: presentado el tres de enero dos mil trece, en esta Corte. 
B) Actos reclamados : la accionante señala como agraviantes: a) la sentencia de 
veinticuatro de julio de dos mil doce, dictada por la autoridad denunciada, por medio de 
la cual desestimó el recurso de casación que instó; y b) auto de veintitrés de octubre de 
dos mil doce, en el cual la autoridad recurrida declaró con lugar el recurso de aclaración 
que presentó contra el fallo descrito en la literal que precede. C) Violaciones que 
denuncia: los derechos de  defensa, debida tutela judicia l y al principio jurídico del 
debido proceso. D) Relación de los hechos que motivan el amparo : de lo expuesto 
por la entidad postulante en el escrito de interposición de la acción se resume: D.1) 
Producción de los actos reclamados: a) derivado de la discrepancia de la clasificación 
arancelaria, contenida en la declaración aduanera presentada para la importación de 
tableros de fibra de madera que realizara la entidad Distribuciones Globales, Sociedad 
Anónima, la administración tributaria determinó ajustes a los derechos arancelarios de 
importación; b) dentro de la sustanciación del proceso administrativo aludido, con fecha 
veintitrés de octubre de dos mil tres, se emitió la resolución SAT guión IA guión AC guión 
doscientos cuarenta y uno guión dos mil tres (S AT-IA-AC–241-2003), en la cual se 
confirmaron los ajustes formulados con antelación, decisión impugnada por la entidad 
contribuyente mediante recurso de revocatoria, cuya desestimatoria fue objetada 
mediante apelación, el cual también fue declarado sin lug ar por el Directorio de la 
Superintendencia de Administración Tributaria; c) ante tal circunstancia la entidad 
contribuyente promovió proceso contencioso administrativo ante la Sala Tercera del 
Tribunal de los Contencioso Administrativo, órgano jurisdiccio nal que en pronunciamiento 
de diecisiete de mayo de dos mil diez declaró con lugar la demanda instada; d) en 
desacuerdo con el fallo antes relacionado el referido sujeto procesal promovió, ante la 
Cámara Civil de la Corte Suprema de Justicia, recurso extra ordinario de casación por 
motivo de fondo e invocó como submotivo el error de derecho en la apreciación de las 
pruebas, el cual fue declarado sin lugar el veinticuatro de julio de dos mil doce –primer 
acto reclamado-; posteriormente instó aclaración, la que fue acogida en fallo de veintitrés 
de octubre del mismo año. D.2) Agravios que se reprochan a los actos reclamados: 
estima que con la emisión del acto reclamo, la autoridad impugnada lo dejó en estado de 
indefensión porque al conocer del recurso de casac ión, convalidó la errónea aplicación e 
interpretación del artículo 190 del Código Procesal Civil y Mercantil, que realizó la Sala 
Tercera del Tribunal de lo Contencioso Administrativo , lo que conllevó a que únicamente 
Expediente 12-2013 2 
 
le diera valor probatorio a los medios  de convicción aportados por la entidad 
contribuyente y no a los suyos. D.3) Pretensión: solicitó que se le otorgue amparo en el 
sentido de dejar en suspenso, en forma definitiva, los actos señalados como agraviantes. 
E) Uso de recursos: ninguno. F) Casos de procedencia: invocó los contenidos en el 
artículo 10 de la Ley de Amparo, Exhibición Personal y de Constitucionalidad.  G) Leyes 
violadas: artículos 12, 44, 175, 204 de la Constitución Política de la República de 
Guatemala; 190 y 621 del Código Procesal Civil y Mercantil.  
II. TRÁMITE DEL AMPARO 
A) Amparo provisional : no se otorgó.  B) Terceros interesados : a) Procuraduría 
General de la Nación; y, b) Distribuciones Globales, Sociedad Anónima. C) Antecedente 
remitido: expedientes acumulados de casación cero un mil dos guión dos mil once guión 
cero cero cien (01002-2011-0100) de la Cámara Civil de la Corte Suprema de Justicia. D) 
Medios de comprobación: el antecedente remitido.  
 III. ALEGACIONES DE LAS PARTES 
A) La Superintendencia de Administración Tributaria reiteró los argumentos 
vertidos en el escrito de interposición. Solicitó que se le otorgue la protección 
constitucional en definitiva y, como consecuencia, se dejen en suspenso las resoluciones 
señaladas como actos reclamados. B) La Procuraduría General de  la Nación 
manifestó que es procedente otorgar la protección constitucional instada en virtud que la 
Cámara Civil de la Corte Suprema de Justicia, debió de entrar a conocer los argumentos 
plasmados por la interponente dentro de la casación planteada, ya qu e existe violación a 
los derechos constitucionales enunciados.  C) El Ministerio Público expuso que del 
estudio de las actuaciones se advierte que el acto reclamado no conlleva agravio alguno a 
la amparista, porque se advierte que la accionante aportó las p ruebas que consideró 
necesarias, presentó sus alegatos e interpuso los recursos que la ley establece para 
impugnar las resoluciones judiciales, situación que evidencia que durante la tramitación 
del relacionado proceso no se incurrió en violación alguna a los derechos constitucionales. 
Lo que se pretende con el amparo instado es más bien que se revisé el actuar de los 
tribunales ordinarios ya que los argumentos de la amparista giran en torno a las 
valoraciones y apreciaciones realizadas por los tribunales r evisores de la juridicidad. Lo 
anterior hace concluir que el acto reclamado fue emitido en cumplimiento de las leyes 
aplicables al caso concreto, por lo que la presente acción constitucional de amparo debe 
ser declara sin lugar.  
CONSIDERANDO 
-I- 
La expect ativa de prosperabilidad de una solicitud de tutela constitucional 
planteada contra una sentencia de casación está inescindiblemente supeditada a la 
circunstancia de que el  postulante aporte al Tribunal de Amparo razonamientos lógico -
jurídicos directamente orientados a revelar cómo se ha trastocado su esfera de derechos 
esenciales al dictarse tal fallo. No es el mero criterio adverso que haya expresado la 
autoridad impugnada al efectuar el análisis propio de ese mecanismo extraordinario de 
impugnación (sobre el submotivo de procedencia invocado por el casacionista) el punto 
acerca del cual debe desplegarse el desarrollo argumentativo de la amparista, sino sobre 
la relevancia constitucional -expresada en la afectación negativa de sus derechos - que, a 
su juicio, supone la manera en que lo ha hecho, no bastando para el efecto el señalar 
como tal el mero sentido contrario de su pretensión.  
Expediente 12-2013 3 
 
.-II- 
En el presente caso, la Superintendencia de Administración Tributaria señala como 
agraviante i) la sentencia de veinticuatro de julio de dos mil doce, dictada por la  Cámara 
Civil de la Corte Suprema de Justicia , por medio de la cual desestimó el recurso de 
casación que instara por motivo de fondo, submotivo de error de derecho en la 
apreciación de la prueba, el veinticuat ro de julio de dos mil doce; y ii) el auto de 
veintitrés de octubre de dos mil doce, dictado por el mismo órgano jurisdiccional, en el 
cual se declaró con lugar el recurso de aclaración que presentó contra el fallo descrito 
anteriormente.  
La entidad accio nante afirma que le causa agravio el hecho de que la autoridad 
reprochada, con su actuar, convalidó la errónea interpretación y aplicación que realizara 
la Sala Tercera del Tribunal de lo Contencioso Administrativo, del artículo 190 del Código 
Procesal Civil y Mercantil, al desestimar el recurso de casación que instara.  
-III- 
En reiteración de la línea jurisprudencial que ha sostenido esta Corte sobre el 
particular, cabe enfatizar que cuando se trata de una pretensión de amparo cuyo marco 
de referencia es un proceso judicial, si bien el estudio que se realiza sobre la resolución a 
la que se imputa agravio conlleva, naturalmente, la revisión de su contenido, esta no se 
produce a manera de constituir a la referida garantía constitucional en grado adicional del 
conocimiento de fondo sobre la litis, es decir, en control de pura legalidad o acaso en 
simple correctivo procedimental. Esa revisión tiene lugar con el único propósito de 
verificar que la actuación del órgano jurisdiccional armonice con el ordenamiento jurídico 
aplicable y denote plena observancia de los derechos fundamentales de las partes. Tales 
son los términos que corresponden a esa labor intelectiva en ese contexto, de 
conformidad con el objeto que asignó el legislador constituyente a la referida in stitución 
procesal dentro del sistema de defensa del orden constitucional, recogido en los artículos 
265 de la Constitución Política de la República de Guatemala y 8 de la Ley de Amparo, 
Exhibición Personal y de Constitucionalidad. 
-IV- 
Del análisis de las  actuaciones se establece que la entidad compareciente señala, 
concretamente, como motivo de agravio del primer acto reclamado que “… tanto la Sala 
Sentenciadora como la Cámara Civil de la Corte Suprema de Justicia consideraron que los 
documentos presentados por la entidad contribuyente eran suficientes medios de prueba, 
para determinar la fracción arancelaria al otorgarle un valor probatorio superior a los 
medios de prueba propuestos por la Superintendencia de Administración Tributaria, toda 
vez que dichos documentos no cumplen con los requisitos establecidos en la ley para 
poder considerarse como medios de prueba dentro de un proceso judicial …” para ese 
efecto arguyó los requisitos que contempla el artículo 190 del Código Procesal Civil y 
Mercantil, para qu e los documentos otorgados en el extranjero puedan producir efectos 
en Guatemala y refirió cómo los medios de convicción aportados por la entidad 
contribuyente no cumplían estos, así mismo señaló que sus medios de convicción fueron 
emitidos por funcionario s y empelados públicos Guatemaltecos, lo cual hace que estos 
produzcan y hagan plena prueba. Es decir, la postulante en su escrito de interposición de 
amparo no explica en qué consiste la interpretación errónea  que le reprocha a la 
autoridad impugnada ni c ómo tal circunstancia repercute en detrimento de sus derechos 
fundamentales. Primero expone los mismos argumentos con fundamento en los cuales 
Expediente 12-2013 4 
 
instó la casación aludida, que por sí solos no constituyen asidero suficiente para 
demostrar el agravio presuntamente producido; a partir de ello propone la intelección que 
estima apropiada, de ciertas locuciones contenidas en el artículo 190 ibídem, pero no la 
contrasta con la que sostuvo el tribunal de casación, ni puntualiza en qué radica la 
distorsión lesiva que reprocha al enfoque interpretativo de este.  
Por tal razón, se desnaturalizaría la función restauradora de la presente garantía 
constitucional, al pretender que esta Corte accediera a evaluar si los medios de convicción 
aportados por las partes, surten ple na prueba en el proceso contencioso administrativo, 
como puede advertirse, tal extremo no guarda relación alguna con la interpretación de la 
norma aludida, evidenciándose la inconformidad con el aparente  inadecuado o falso 
encuadramiento de la situación fáctica aludida con el supuesto jurídico establecido en ley, 
y no la interpretación errónea o inadecuada del precepto referido. 
Lo anteriormente expuesto hace concluir que la amparista pretende trasladar al 
plano constitucional la discusión de temas que ya f ueron debatidos ante las autoridades 
competentes en el ámbito jurisdiccional ordinario y, sobre los cuales ya obtuvo 
pronunciamiento, pues la autoridad impugnada analizó las razones que la ahora 
reclamante sostuvo en el proceso y, conforme a esto emitió su  sentencia, en la esfera de 
las facultades que por disposición legal están conferidas a esa autoridad y, como 
consecuencia, no constituye función propia del amparo, pues de hacerlo, se suplantaría 
en el ámbito constitucional, una función ordinaria y estarí a accediéndose a constituir esa 
garantía en una instancia revisora. 
En lo referente al segundo acto reclamado -resolución de veintitrés de octubre de 
dos mil doce-, se determina que la postulante no indicó los agravios que le reprocha a la 
decisión en ella  contenida, por lo que este Tribunal está imposibilitado de emitir 
pronunciamiento alguno, en virtud que no le corresponde suplir tal deficiencia. 
Con fundamento en lo anterior, se evidencia que el proceso promovido deviene 
notoriamente improcedente y así debe resolverse.  
-V- 
Conforme lo dispuesto en los artículos 44 y 46 de la Ley de Amparo, Exhibición 
Personal y de Constitucionalidad, es obligación del Tribunal decidir sobre la carga de las 
costas, así como la imposición de la multa correspondiente a la abogada patrocinante. No 
obstante lo anterior, este Tribunal considera que en el presente caso no debe condenarse 
al pago de las costas procesales a la entidad postulante del amparo, por presumirse 
buena fe en su actuar, ni imponer la multa respectiva a la  abogada patrocinante por 
defender intereses del Estado.  
LEYES APLICABLES 
Artículos citados, y 265, 268, 272 inciso b), de la Constitución Política de la 
República de Guatemala; 8, 10, 11, 42, 49, 149, 163, inciso b), 184, 185 de la Ley de 
Amparo, Exhibición Personal y de Constitucionalidad; 35 del Acuerdo 1 -2013 de la Corte 
de Constitucionalidad. 
POR TANTO 
La Corte de Constitucionalidad, con base en lo considerado y leyes citadas, 
declara: I) Deniega  el amparo solicitado por la Superintendencia de Adminis tración 
Tributaria contra la Corte Suprema de Justicia, Cámara Civil . II) No se hace especial 
condena en costas, ni se impone multa a la abogada patrocinante, por las razones 
señaladas en la parte considerativa del presente fallo. III) Notifíquese y remíta se 
Expediente 12-2013 5 
 
certificación de lo resuelto al tribunal de origen. 
 
HÉCTOR HUGO PÉREZ AGUILERA 
PRESIDENTE 
 
ROBERTO MOLINA BARRETO                                   GLORIA PATRICIA PORRAS ESCOBAR 
           MAGISTRADO                                                                    MAGISTRADA 
 
ALEJANDRO MALDONADO AGUIRRE                      MAURO RODERICO CHACÓN CORADO 
                 MAGISTRADO                                                             MAGISTRADO 
 
GEOVANI SALGUERO SALVADOR 
                      SECRETARIO GENERAL a.i"""
}












collection.insert_one(documento)

print("Sentencia insertada correctamente 🚀")