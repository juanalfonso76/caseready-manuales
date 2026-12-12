## 1. Qué es CaseReady

CaseReady by formspreparer.com organiza los documentos de un expediente de inmigración, compara los formularios con los documentos de identidad y prepara un borrador de revisión con citas literales. No da asesoría legal: todo informe es un borrador hasta que una persona lo revisa y lo aprueba.

Hay dos ediciones con la misma imagen (barra lateral oscura, acentos dorados y el logotipo CaseReady):

| Edición | Dónde corre | Para quién | IA disponible |
| --- | --- | --- | --- |
| Portal en línea | formspreparer.com/caseready | Administradores, preparadores, revisores y clientes | Claude (Anthropic), solo con autorización |
| CaseReady Local | La Mac del preparador (http://127.0.0.1:3217) | Uso personal del preparador | Ollama en la Mac, o Claude, Gemini o ChatGPT con el botón IA |

El portal en línea sirve a la vez para la **Revisión por caso** (el servicio de US$99 que hace el equipo de Forms Preparer) y para **CaseReady Equipo**, la suscripción por usuario para firmas. Cada firma trabaja en su propio espacio y solo ve sus datos. Lo propio de las firmas (equipo, invitaciones, marca, suscripción y acceso de soporte) está en el **Manual de CaseReady Equipo**.

**Principios que aplican en todo el manual**

- **Privacidad:** el texto de los documentos solo sale de la computadora o del servidor cuando autorizas una IA externa en cada análisis.
- **Citas literales:** cada dato y cada observación muestra la página y la frase de donde sale.
- **Revisión humana:** la IA sugiere; tú decides. Ningún informe se entrega al cliente sin tu revisión.
- **Sin recortes silenciosos:** si un lote supera los límites, CaseReady lo rechaza y te lo dice; nunca corta texto sin avisar.

## 2. Primeros pasos en el portal en línea

Entra en **formspreparer.com/caseready** con tu cuenta de Google autorizada. El portal reconoce tu rol y muestra solo lo que te corresponde.

| Rol | Qué ve y qué puede hacer |
| --- | --- |
| Dueño de la firma | Todo lo del administrador, más el equipo, la marca, la suscripción, el acceso de soporte y la aprobación de lecciones |
| Administrador | Todos los expedientes de su firma: documentos, análisis, cotejo, mociones, corroboración, revisión y entrega, revisores y administración |
| Preparador / abogado | Ve solo sus expedientes en «Mis expedientes»; el preparador avanza fases y ambos registran su revisión |
| Cliente | Su propio expediente: estado de sus documentos e informe final cuando se entrega |

Si trabajas con más de una firma, el recuadro con el nombre de la firma en la barra lateral muestra **Cambiar de firma**: elige la firma y el portal muestra solo sus expedientes.

**Pantalla principal**

- **Barra lateral:** Expedientes, Documentos y Drive, Análisis, Cotejo de formulario, Mociones y citas, Corroborar información, Revisión y entrega, Equipo, Suscripción (firmas suscritas) o Firmas (administración de la plataforma), Configuración, Revisores y Administración general.
- **Cabecera:** el selector de idioma **ES / EN** cambia la interfaz y el idioma de los nuevos análisis; no traduce informes ya guardados.
- **Indicadores:** expedientes, entregas pendientes, informes disponibles y documentos aprobados.
- **Expediente activo:** el recuadro dorado indica con qué expediente trabajas. Usa **Cambiar expediente** antes de cargar documentos de otro cliente.

[[IMG es-u-portal.png|Pantalla principal del portal con un expediente abierto (datos ficticios).]]

**Barra de progreso**

Mientras el sistema procesa algo que tarda (leer documentos o archivos de Drive, analizar, cotejar, revisar una moción o la revisión previa), aparece una barra arriba del área de trabajo con el tiempo transcurrido. Cuando hay varios archivos muestra también el porcentaje, el archivo en curso y su nombre; en el resto de las fases la barra se mueve sin porcentaje. Sigue visible si cambias de pestaña y desaparece al terminar. CaseReady Local tiene la misma barra.

[[IMG es-u-progress.png|Barra de progreso al leer dos documentos de prueba.]]

**Abrir un expediente**

1. Ve a **Expedientes**. Cada contratación pagada aparece con su código (por ejemplo, CR-E3FE1BF9) y el correo del cliente.
2. Pulsa **Abrir documentos y análisis**.
3. Comprueba en la parte superior que la contratación seleccionada es la correcta.

## 3. Documentos y Drive

Los documentos se cargan como un **lote** del expediente. La extracción de texto y el OCR se hacen en el servidor, sin IA; el archivo original temporal se elimina tras la lectura.

1. En **Documentos y Drive**, pulsa **Nuevo lote de documentos reales**.
2. Carga PDF, PNG o JPEG con **Cargar PDF, PNG o JPEG**, o impórtalos desde la **carpeta privada del expediente** en Google Drive.
3. Revisa el texto de cada página. Las páginas marcadas **OCR: cotejo obligatorio** vienen de una imagen: compáralas con el original.
4. Para cada documento elige **Aprobar**, **Marcar con observación** (con nota) o déjalo pendiente. El cliente ve este estado en su portal.

| Límite por lote | Valor |
| --- | --- |
| Archivos | 12 |
| Tamaño por archivo | 16 MB |
| Páginas por PDF | 50 |
| Páginas por análisis | 100 |
| Texto por análisis | 300 KB |
| Análisis por contratación | 3 |

**Lecturas largas:** la lectura de un PDF grande o de un manuscrito sigue en el servidor aunque tarde varios minutos; mientras, verás «Procesando de forma privada…». Mantén la página abierta hasta que el documento aparezca en el lote.

**Páginas en blanco:** una página sin texto legible (separador, página de firmas o sello) ya no detiene la lectura. Queda en el lote con el aviso **«[Página N sin texto legible: revisa el original]»** y la etiqueta **Sin texto legible: revisa el original**. Solo se rechaza el documento si ninguna página tiene texto.

**Documentos manuscritos (leer con IA)**

El OCR normal no reconoce bien la escritura a mano. Para un documento manuscrito:

1. Marca **Documento manuscrito (leer con IA)**, junto a la carga de archivos o a la importación desde Drive.
2. Marca **El cliente autorizó enviar las imágenes de este documento a Anthropic Claude.** Sin esa autorización no se envía nada.
3. Carga o importa el documento. Las imágenes de cada página se envían a Claude para transcribirlas; no se guardan allí ni en el servidor.
4. Revisa el texto contra el original: las palabras dudosas aparecen como **[¿palabra?]**, las ilegibles como **[ilegible]**, y también se marcan **[firma]**, **[sello]** y **[página en blanco]**. Las páginas leídas así llevan la etiqueta **Manuscrito leído con IA: cotejo obligatorio**.

Cada página cuenta contra el presupuesto mensual de IA. Usa esta opción solo para documentos escritos a mano: un documento a máquina se lee bien con el OCR normal, sin costo.

[[IMG es-u-hw.png|Opción «Documento manuscrito» con la autorización del cliente.]]

**PDF rellenables:** CaseReady lee también los valores escritos en los campos del formulario (por ejemplo, el número A del I-589). Aparecen al final de la página bajo «Datos escritos en los campos del formulario».

**Duplicados**

- Al cargar un archivo que ya está en el lote, aparece un aviso: **copia exacta** o **versión parecida en un X %**.
- La tarjeta **Duplicados detectados** lista cada par. En una copia exacta, **Quitar D3 (copia)** deja solo el original; en una versión parecida puedes quitar cualquiera de las dos.
- También señala **entradas repetidas en formularios**: el mismo valor en campos numerados, como «Child 1» y «Child 2».
- Quitar un documento solo lo saca del lote; el archivo original no se toca.

[[IMG duplicados.png|Tarjeta «Duplicados detectados» (datos de prueba).]]

## 4. Cotejo de formulario

El cotejo pone lado a lado los datos de la **planilla** (el formulario llenado, por ejemplo el I-589) y los de los documentos de identidad (pasaporte, I-94, I-220A, actas). La extracción inicial usa reglas locales, sin IA.

1. Abre **Cotejo de formulario**. CaseReady propone la planilla (el documento con más datos escritos o con el número del formulario en el nombre) y detecta el tipo de formulario.
2. Revisa la línea de ayuda bajo la planilla. Si dice **«tiene pocos datos escritos»**, elegiste un documento que no es el formulario llenado: cámbialo.
3. Confirma los documentos marcados para comparar (los demás del lote vienen marcados) y pulsa **Cotejar**.
4. Revisa cada fila. Cada valor muestra la página y la frase de origen.

[[IMG cotejo.png|Cotejo de un I-589 con el pasaporte (datos de prueba).]]

**Formularios que reconoce**

| Formulario | Qué compara |
| --- | --- |
| I-589 · Asilo | Nombre, fecha y país de nacimiento, número A, pasaporte, I-94 y última entrada |
| I-485 · Ajuste de estatus | Identidad, número A, pasaporte e I-94 |
| I-130 · Petición de familiar | Datos del peticionario y del beneficiario |
| I-130A · Cónyuge beneficiario | Identidad, dirección y los padres (Parent 1 y Parent 2) contra el acta de nacimiento, sin importar si la madre o el padre va primero |
| I-864 · Declaración de patrocinio | Datos del patrocinador y del inmigrante patrocinado |
| I-864A · Miembro del hogar | Datos del miembro del hogar y del inmigrante patrocinado |
| I-131 · Documento de viaje | Identidad, número A, recibo, nacionalidad e I-94 |
| I-693 · Examen médico | Identidad, número A y dirección en EE. UU. |
| I-765 · Permiso de trabajo | Identidad, número A, recibo e I-94 |
| N-400 · Naturalización | Identidad, número A y datos de residencia |

| Sello | Significado | Qué hacer |
| --- | --- | --- |
| Coincide (verde) | El dato es igual en la planilla y el documento, aceptando formatos distintos de fecha, nombres incompletos o países como gentilicio | Nada |
| No coincide (rojo) | Los valores son distintos | Corrige la planilla o anota la discrepancia |
| Pendiente (ámbar) | Falta el dato en algún lado | Complétalo a mano o con la IA |

**Acciones del cotejo**

- **Editar un valor** y **Guardar cambios**: queda marcado como manual.
- **Completar vacíos con IA** (requiere autorización): solo acepta valores que aparecen literalmente en la página.
- **Revisar datos con IA:** da una opinión por fila (Coincide, No coincide, Dudoso). No cambia valores ni sellos.
- **Añadir discrepancias al borrador:** pasa las filas en rojo al informe de revisión.
- **Exportar CSV** (edición local) para abrirlo en Excel.

**Revisión previa a la presentación**

Bajo el cotejo aparece una lista de control: campos obligatorios vacíos, pasaporte vencido o por vencer, edición del formulario y tasa según las reglas guardadas, pruebas que faltan, firmas y confirmaciones manuales. Resuelve las alertas altas y marca las confirmaciones antes de presentar.

**Reglas de presentación**

Cada formulario guarda sus ediciones aceptadas, la tasa vigente, la página oficial de USCIS de donde salen y la fecha en que se verificaron. La revisión avisa **«Reglas de presentación sin configurar»** si faltan, **«desactualizadas»** si tienen más de 30 días y da una alerta alta si la planilla usa una edición que no está en la lista. Antes de presentar, confirma siempre la página del formulario en uscis.gov.

| Formulario | Ediciones aceptadas | Tasa (G-1055, verificada el 8 de diciembre de 2026) |
| --- | --- | --- |
| I-130 | 04/01/24 | $675 en papel / $625 en línea |
| I-130A | 04/01/24 | Sin tasa propia; va con el I-130 |
| I-131 | 04/22/26 (la 01/20/25 solo hasta el 20/12/2026) | Permiso de viaje: $630 en papel; $580 en línea con I-485 pendiente |
| I-485 | 09/18/26 | $1,440 en papel / $1,390 en línea; menor de 14 con un padre $950 / $900 |
| I-589 | — | $100 + tasa anual de asilo si el caso sigue pendiente |
| I-693 | 01/20/25 (la 03/09/23 solo si el médico firmó hasta el 2/7/2025) | $0 a USCIS; el cirujano civil cobra aparte |
| I-765 | 08/21/25 (la 09/15/26 no se acepta) | $520 en papel / $470 en línea; asilo (c)(8) inicial $0 + $570 adicional |
| I-864 e I-864A | 08/24/26 | $0 ante USCIS |
| N-400 | 01/20/25 | $760 en papel / $710 en línea; reducida $380 solo en papel |

**Alertas propias de cada formulario**

| Formulario | Alerta | Nivel |
| --- | --- | --- |
| I-131 | Permiso de viaje: desde *Matter of Delcarmen-Lara* (BIA 2026) salir con un I-512L cuenta como salida para la inadmisibilidad de 3 o 10 años; lo valora el abogado | Alta |
| I-485 | Direcciones de envío nuevas desde el 1/12/2026 (plazo de gracia con matasellos hasta el 4/1/2027); el I-765 y el I-131 pagan aparte | Media / Info |
| I-693 | Debe ir en el mismo paquete que el I-485; sobre sellado del cirujano civil (en línea: guardar original y sobre); edición 03/09/23 según la fecha de firma | Alta / Media |
| I-765 | Edición 09/15/26 no aceptada; asilo (c)(8): 150 días de I-589 pendiente y tarifa adicional de $570 en pago separado; direcciones nuevas | Alta / Media |
| N-400 | Parte 10 y tarifa (completa, reducida o exención); la reducción y la exención solo en papel; se puede presentar 90 días antes de cumplir la residencia | Media / Info |

**I-589 rellenable:** cuando el PDF tiene campos con nombres genéricos, CaseReady lee por su posición la dirección actual, la fecha de la última entrada, el I-94 y el número de pasaporte. Revisa estos valores con su cita.

## 5. Mociones y control de citas

La pestaña **Mociones y citas** revisa escritos legales del expediente: mociones ante la corte de inmigración o la BIA, declaraciones suplementarias, cartas y otros escritos. Comprueba que las normas citadas existan y digan lo que el escrito afirma, y en una moción revisa además la forma, el contenido mínimo y el plazo. No valora el fondo ni la estrategia: eso corresponde al abogado responsable.

1. Carga el escrito en el lote de documentos (PDF o imagen), como cualquier otro documento.
2. Abre **Mociones y citas** y elige el **Documento**. CaseReady propone el que tenga «moción», «motion» o «suplementaria» en el nombre.
3. Elige el **Tipo de revisión** pulsando una de las dos tarjetas: **Moción** (revisa forma, contenido mínimo, plazo y citas) o **Solo citas** (declaración suplementaria, escrito o carta).

[[IMG es-u-mode.png|Tarjetas de «Tipo de revisión».]]

4. En una moción, elige el **Tipo de moción** y escribe la fecha que pide el formulario (por ejemplo, la fecha de la orden administrativa final).
5. Deja marcada la casilla **Cotejar los datos del escrito** (viene marcada) y pulsa **Revisar citas y moción**. El resultado queda guardado en **Revisiones guardadas** y se puede eliminar.
6. Al final del resultado aparece **Siguiente paso: corroborar información**. Pulsa **Continuar a corroborar información** para registrar la fuente con la que confirmas cada requisito que falta, cada cita que no se pudo verificar y cada dato que no coincide (capítulo 7).

**Control de citas con eCFR**

Para cada reglamento citado (8 C.F.R. y otros títulos del C.F.R.), CaseReady consulta eCFR (ecfr.gov) y muestra el encabezado vigente de la sección y un enlace **Ver en eCFR**. Solo se envía a eCFR el número de la norma; el texto del escrito no sale del servidor ni de la Mac.

| Estado | Significado | Qué hacer |
| --- | --- | --- |
| Verificada en eCFR (verde) | La sección existe y está vigente; el párrafo y, si se citó textualmente, el texto aparecen en la versión vigente | Nada |
| Párrafo no encontrado (rojo) | La sección existe, pero no tiene el párrafo citado, por ejemplo (b)(9) | Corrige el párrafo en el escrito |
| Texto citado no coincide (rojo) | Las palabras entre comillas no aparecen en la sección vigente | Copia el texto exacto desde eCFR |
| No existe en eCFR / Sección derogada (rojo) | La norma no existe o ya no está vigente | Revisa la cita con el abogado |
| Verificar en fuente oficial (ámbar) | Estatutos (INA, 8 U.S.C.) y jurisprudencia (Matter of…, casos federales): eCFR no los cubre | Verifícalos en la fuente oficial y su historial posterior |
| Sin verificar (ámbar) | eCFR no respondió | Repite la revisión más tarde |

[[IMG mociones-citas.png|Citas de una moción de prueba: dos verificadas, una con párrafo inexistente y tres para verificación manual.]]

**Revisión de mociones**

Tipos disponibles: reabrir y reconsiderar ante la corte de inmigración, reabrir y reconsiderar ante la BIA, aplazamiento (continuance), cambio de sede (venue) y otra moción.

- **Plazo:** CaseReady calcula el vencimiento con la regla de cada tipo (por ejemplo, 90 días para reabrir y 30 para reconsiderar ante la corte, según 8 C.F.R. § 1003.23(b)(1)) y lo marca **A tiempo**, **Urgente** (7 días o menos) o **Vencido**. Son días naturales desde la fecha indicada: puede haber excepciones o reglas especiales, que confirma el abogado.
- **Contenido mínimo:** por ejemplo, hechos nuevos y pruebas en una moción para reabrir, o errores de hecho o de derecho con autoridad pertinente en una moción para reconsiderar.
- **Forma:** número A, título, portada, orden propuesta (corte de inmigración), certificado de notificación y firma. La comparecencia del abogado (EOIR-28 / EOIR-27) y la tasa o la exención quedan como **Verificar en fuente oficial** si no aparecen en el escrito.
- **Anexos mencionados:** lista los «Exhibit», «Tab» o «Anexo» citados para que compruebes que estén adjuntos.
- **Normas de esta revisión:** las reglas en las que se basa la revisión también se verifican en eCFR cada vez, con su encabezado vigente.

[[IMG es-u-legal-next.png|Citas del escrito y el paso siguiente: «Continuar a corroborar información» (datos ficticios).]]

[[IMG mociones-plazo.png|Plazo de una moción para reabrir de prueba: 90 días desde la orden final, calculado y marcado «A tiempo».]]

**Cotejo de datos**

Con la casilla marcada, CaseReady compara los datos del escrito con los demás documentos del lote y, en el portal en línea, con el abogado asignado en el expediente. Cada dato muestra el valor, la página y la cita literal de cada lado.

| Grupo | Datos que se cotejan |
| --- | --- |
| Identidad | Nombre completo, número A, fecha de nacimiento, nacionalidad |
| Dirección | Dirección actual |
| Proceso | Corte o sede, juez de inmigración, fecha de la audiencia, fecha de la orden o decisión |
| Representante | Abogado o representante, EOIR ID, número de colegiatura (Bar) |

| Resultado | Significado | Qué hacer |
| --- | --- | --- |
| Coincide (verde) | El dato del escrito coincide con todas las fuentes | Nada |
| No coincide (rojo) | Difiere de todas las fuentes, o el escrito usa dos números A distintos (se indica la página de cada uno) | Corrige el escrito o confirma cuál es el dato correcto; usa un solo número A en todas las páginas |
| Revisar (ámbar) | Coincide con una fuente y difiere de otra, o es una dirección distinta | Confirma con el documento más reciente; una dirección nueva, con el cliente y el EOIR-33 |
| No aparece en el escrito (ámbar) | Está en los documentos, pero no en el escrito. El nombre completo y el número A se marcan siempre que falten, aunque ningún documento del lote los tenga | Añádelo si el escrito lo necesita (el nombre y el número A siempre, en el encabezado) |
| Sin fuente en el lote (ámbar) | Está en el escrito, pero no en ningún documento | Verifícalo con el documento original |

Los datos que no aparecen ni en el escrito ni en los documentos se listan debajo de la tabla. Las fechas se comparan por el día, aunque una lleve hora y la otra no.

**Cómo lee CaseReady el escrito.** Los datos se buscan en el propio escrito, sin IA, con estos formatos de encabezado:

| Formato del escrito | Ejemplo (datos ficticios) |
| --- | --- |
| Encabezado a dos columnas separadas por «)» | In the Matter of: ) LUCIA EJEMPLO GARCIA, ) File No.: A 123 456 789 ) Respondent. |
| Encabezado que el PDF entrega en una sola línea | IMMIGRATION COURT MIAMI, FLORIDA In the Matter of: ) ) LUCIA EJEMPLO GARCIA … |
| Apellido primero | Respondent: GARCIA, Lucia Ejemplo |
| Mayúsculas con el número A al lado | IN THE MATTER OF: LUCIA EJEMPLO GARCIA      A# 123-456-789 |
| Encabezado en español | En el asunto de: Lucía Ejemplo García · Número A: 123456789 |
| Nombre dentro del texto | Respondent Lucia Ejemplo Garcia (A123456789) respectfully requests… |

- **Número A:** acepta A 123 456 789, A-123-456-789, A# 123-456-789, A123456789, File No., Alien No., A-Number y Número A.
- **Juez:** acepta Immigration Judge, Judge, Hon., Honorable y Juez de Inmigración, y guarda solo el nombre (sin «Hon.»).
- **Próxima audiencia:** acepta Next Hearing, Hearing Date, Master/Individual Hearing, Próxima audiencia y Fecha de la audiencia, con o sin hora.
- **Corte:** guarda la sede completa (por ejemplo, MIAMI, FLORIDA).
- **Nombres:** se comparan sin importar mayúsculas, acentos ni el orden apellido-nombre, así que «GARCIA, Lucia Ejemplo» coincide con «Lucía Ejemplo García».
- Las fórmulas de cortesía («Respondent respectfully requests…») no se toman como nombre.

Las revisiones guardadas antes del 12 de diciembre de 2026 conservan su resultado; vuelve a ejecutar la revisión de la moción para ver el cotejo con estas reglas.

[[IMG es-u-datos.png|Cotejo de datos de una moción de prueba: número A y dirección para revisar (datos ficticios).]]

**Revisar datos dudosos con IA (opcional).** Si hay datos que no coinciden o faltan, aparece **Revisar datos dudosos con IA**. En el portal en línea usa Claude y pide marcar la autorización para enviar el texto del escrito y de los documentos. En CaseReady Local usa Ollama y el texto no sale de la Mac. Solo se acepta un valor si aparece literalmente en la cita de la página indicada; el resto se descarta.

En el portal en línea, la pestaña la usa el administrador. En CaseReady Local está en la barra lateral como **Mociones y citas** y funciona igual con los documentos guardados en la Mac.

## 6. Lecciones de la firma

CaseReady aprende de las correcciones del equipo sin reentrenar ningún modelo. Cada vez que alguien corrige un valor del cotejo, aprueba u observa un documento, corrobora información o arregla una cita, CaseReady guarda una **señal** anonimizada (sin nombres, fechas, números A, recibos ni direcciones) durante 12 meses. Con esas señales escribes **lecciones**: reglas cortas que CaseReady aplica en adelante, solo cuando están aprobadas.

**Tipos de lección**

| Tipo | Qué hace | Dónde se aplica |
| --- | --- | --- |
| Etiqueta alternativa de un campo | Enseña al cotejo otra forma en que aparece un campo en los documentos, por ejemplo «Arribo al país» para la fecha de entrada. Es una regla fija: no usa IA | Cotejo de formulario |
| Instrucción para la IA | Añade una regla a las indicaciones de la IA, por ejemplo qué dirección tomar del I-589. Se usan como máximo las 10 aprobadas más recientes de cada módulo | Cotejo de formulario (llenado con IA) y revisión previa a la presentación |

**Crear una lección**

1. Abre **Configuración** y elige la subpestaña **Lecciones**. No hace falta seleccionar un expediente.
2. Elige el **Módulo**, el **Tipo**, el **Formulario** (o «Todos») y, si aplica, el **Campo**. Una etiqueta alternativa necesita el campo y la etiqueta tal como aparece en el documento (3 caracteres o más).
3. Escribe la regla. Si quieres, añade un ejemplo de **antes** y **después**: se anonimiza al guardarse.
4. Pulsa **Proponer lección**. Queda como **Propuesta** y todavía no se aplica.

Atajo: en **Señales recientes**, el botón **Crear lección** abre el formulario con el formulario, el campo y el ejemplo de esa corrección ya puestos; solo falta escribir la regla.

**Aprobar, editar y retirar**

- **Aprobar** activa la lección desde ese momento. En el portal en línea, las lecciones de la plataforma solo las aprueba su responsable (info@preparadordeformularios.com), y las de cada firma, el dueño de esa firma; los administradores pueden proponer, pero no aprobar. Cada firma usa también las lecciones aprobadas de la plataforma, solo para consulta. En CaseReady Local apruebas tú.
- **Editar** una lección aprobada la devuelve a **Propuesta** con una versión nueva (v2, v3…): hay que aprobarla otra vez.
- **Retirar** deja de aplicarla sin borrarla. **Borrar** solo está disponible para lecciones propuestas.
- Cada lección muestra cuántas veces se ha usado («usada N veces»).

[[IMG lecciones.png|Lecciones de prueba: una etiqueta alternativa propuesta y una instrucción aprobada, con los botones para compartir con Local.]]

**Compartir con CaseReady Local**

Las lecciones se comparten entre el portal en línea y CaseReady Local con un archivo:

1. En la edición de origen, pulsa **Exportar lecciones**. Se descarga un archivo JSON con las lecciones aprobadas y retiradas (las propuestas no se exportan).
2. En la otra edición, pulsa **Importar lecciones** y elige ese archivo. CaseReady indica cuántas lecciones son nuevas, cuántas se actualizaron y cuántas no cambiaron.
3. Una lección solo se actualiza si llega una versión más nueva; una retirada en el origen también queda retirada en el destino.

En el portal en línea, exportar e importar es solo para el propietario. Las señales nunca se exportan: se quedan en el servidor o en la Mac donde se generaron.

**Qué no hace todavía:** el análisis general con IA (cronología y observaciones) no usa las lecciones. La pestaña está solo en la administración: clientes y revisores no la ven.

## 7. Análisis, corroboración, revisión y entrega

El análisis lee todo el lote y genera un borrador: resumen, clasificación de documentos, cronología (de lo más antiguo a lo más reciente) y observaciones, cada una con su cita.

1. En **Análisis**, elige el idioma de salida con **ES / EN**.
2. Marca que revisaste el texto extraído y autoriza el uso de la IA. Sin esa autorización no se envía nada.
3. Pulsa **Analizar documentos**. El análisis corre en segundo plano en el servidor y la pantalla consulta su estado cada pocos segundos, así que puede tardar varios minutos sin cortarse. Mantén la página abierta hasta que aparezca el borrador.
4. Revisa el borrador. Las observaciones sin cita literal se descartan solas.

**Corroborar información**

La pestaña **Corroborar información** registra con qué fuente confirmaste cada punto. Tiene dos partes:

- **Observaciones del informe:** cada observación del borrador guardado.
- **Revisión de moción y citas:** los puntos de la revisión de moción más reciente del expediente: cada requisito que **Falta** o que hay que **Verificar en fuente oficial**, y cada cita que no quedó **Verificada en eCFR**. Si todo se encontró y se verificó, lo indica y no quedan puntos.

Para cada punto elige el **Estado de corroboración** (Pendiente, Corroborado contra fuente, Discrepancia encontrada o No se pudo corroborar), el **Tipo de fuente**, escribe el documento, la página, la referencia o la URL, y qué se cotejó con su resultado y limitaciones. Marca la confirmación y pulsa **Guardar corroboración**. La declaración del cliente no cuenta como corroboración independiente. Corroborar no aprueba el informe ni habilita la entrega. Si vuelves a revisar la misma moción, se muestran los puntos de la revisión nueva.

[[IMG es-u-corro.png|Corroboración de un requisito que falta en una moción de prueba (datos ficticios).]]

**Revisión y entrega**

- Registra la revisión del preparador y, para cerrar el expediente, la revisión de un abogado.
- Genera la vista del informe para el cliente. Los modelos de IA no aparecen en el informe del cliente.
- Entrega el informe: el cliente lo ve en su portal junto al estado de sus documentos.

**Revisores:** el administrador da acceso a revisores por correo y les asigna expedientes. Cada revisor ve solo lo asignado.

**Portal del cliente**

El cliente entra con su cuenta de Google en la misma dirección y solo ve su expediente: **Mi portal**, **Mis documentos** y **Mi informe**. No ve otros clientes, el cotejo, las notas internas ni los controles de administración.

- **Fases:** las 7 fases del expediente, cada una con su fecha.
- **Estado de sus documentos:** cada documento que aprobaste o marcaste con observación, con su nota.
- **Mi informe:** la descarga en PDF y Excel (.csv) se habilita solo cuando entregas el informe.

La tarjeta **Estado del expediente** cambia según el avance:

| Situación | Título que ve el cliente | Mensaje |
| --- | --- | --- |
| Ningún documento revisado | Esperando tus documentos | Carga los documentos en tu carpeta privada para iniciar la preparación |
| Documentos aprobados u observados | Documentos en revisión | Cuántos documentos se revisaron, aprobaron y tienen observación; si hay observaciones, le pide revisarlas en Mis documentos |
| Análisis registrado | Revisión en curso | El equipo completa su revisión antes de habilitar la entrega |
| Informe entregado | Tu informe está disponible | Puede abrirlo y guardarlo en PDF desde Mi informe |

El portal cuenta solo los documentos que ya aprobaste o marcaste con observación: el texto de los documentos no se guarda en el servidor.

[[IMG portal-cliente.png|Portal del cliente con las 7 fases (datos de prueba).]]

**Fases del expediente y avisos por correo**

Cada expediente avanza por 7 fases. El cliente, el preparador y el abogado asignados reciben un correo cada vez que el expediente avanza. Los correos salen desde info@preparadordeformularios.com, solo enlazan al portal y nunca llevan documentos ni el informe.

| Fase | Cómo se completa | Quién recibe el correo |
| --- | --- | --- |
| Pago confirmado | Automática al confirmarse el pago en Stripe; el administrador puede marcarla a mano | Cliente y equipo |
| Documentos recibidos | Automática con la primera decisión sobre un documento, o a mano | Cliente y equipo |
| Documentos aprobados | A mano, por el administrador o el preparador asignado | Cliente y equipo |
| Análisis documental | Automática al guardar el análisis | Cliente y equipo |
| Revisión del preparador | Automática al registrar la revisión del preparador | Cliente y equipo |
| Revisión del abogado | Automática al registrar la revisión del abogado | Cliente y equipo |
| Informe final entregado | Automática al entregar el informe | Cliente, preparador y abogado, con enlace seguro al portal |

1. Abre el expediente y ve a **Revisión y entrega**. El panel **Fases del expediente** muestra las fases, el equipo asignado y el registro de correos.
2. Para una fase manual, pulsa **Avanzar a «…» y avisar al cliente**. Las fases anteriores quedan completas.
3. **Reenviar acceso al equipo** vuelve a enviar el acceso al preparador y al abogado; **Reintentar correos pendientes** reenvía los que fallaron.

Las fases automáticas no se pueden marcar a mano: así nadie se salta la revisión del preparador o del abogado. Los expedientes que ya existían antes de la v8 no reciben correos de fases pasadas.

[[IMG fases-admin.png|Panel de fases del administrador (datos de prueba).]]

[[IMG correo-cliente.png|Correo al cliente cuando se entrega el informe final.]]

**Portal del preparador y del abogado**

1. En **Revisores**, registra al preparador y al abogado con su correo de Google y asígnalos al expediente. Cada uno recibe un correo con acceso.
2. Entran en formspreparer.com/caseready con esa cuenta y ven **Mis expedientes**: solo los casos asignados, con sus fases.
3. Con **Abrir expediente** ven las fases, el estado de los documentos y la revisión. El preparador puede avanzar las fases manuales; el abogado las ve pero no las avanza.

[[IMG portal-preparador.png|Portal del preparador (datos de prueba).]]

## 8. CaseReady Local (Mac)

CaseReady Local guarda los expedientes y el texto en la Mac. Se abre como la app **CaseReady Local** y funciona en el navegador en http://127.0.0.1:3217.

**Reglas incluidas:** Local trae precargadas las reglas de presentación verificadas (capítulo 4). Para cambiar una, usa **Editar** en la tabla **Reglas de presentación**; tu cambio se conserva al actualizar la app.

**Actualizaciones automáticas**

Desde el 9 de diciembre de 2026, CaseReady Local se actualiza sola al abrirse:

1. Al abrir la app, comprueba si hay una versión nueva publicada en el servidor de CaseReady.
2. Solo instala paquetes firmados con la clave de CaseReady. Antes de instalar guarda una copia de la versión actual y, si algo falla, vuelve a ella sola.
3. Si hay un análisis en curso, espera a la próxima apertura.
4. Al terminar, macOS muestra una notificación con la versión instalada. Expedientes, claves y base de datos no se tocan.

Para activarlas en una Mac nueva se usa una sola vez **Activar actualizaciones automaticas.command**. El registro queda en **update.log**, en la carpeta de datos de la app.

**Lector de PDF:** el lector de PDF se compila en cada Mac, así que no llega por la actualización automática. Cuando haya un lector nuevo, abre **Actualizar lector PDF.command** en la Mac principal: compila el lector, lo instala y deja en el Escritorio la carpeta **Lector PDF para MacBook Air** con un instalador para la Mac Intel.

**Reinstalar la app completa:** si hiciera falta, la carpeta **caseready-local** (iCloud Drive › Documentos › Codex › 2026-08-05 › ha › personal) conserva **actualizar.command**. Si macOS bloquea un archivo .command, ve a **Configuración del Sistema › Privacidad y seguridad** y pulsa **Abrir de todos modos**.

**Los dos botones de análisis**

| Botón | Motor | Qué sale de la Mac | Cuándo usarlo |
| --- | --- | --- | --- |
| Analizar en este Mac | Ollama (qwen3:4b) | Nada | Expedientes pequeños o muy sensibles |
| Analizar con IA · proveedor | Claude, Gemini o ChatGPT, el que esté activo | El texto seleccionado, no el PDF | Expedientes grandes o cuando Ollama tarda demasiado |

Antes de enviar a una IA externa aparece una confirmación con la empresa, el modelo, los documentos, las páginas y las llamadas. Puedes **Cancelar** un análisis en curso.

**Configuración IA**

1. Abre **Configuración** y elige la subpestaña **Configuración IA**. Hay una tarjeta para Claude (Anthropic), Gemini (Google) y ChatGPT (OpenAI).
2. Escribe tú la clave de API del proveedor y, si quieres, cambia el modelo.
3. Marca la aceptación de la política de datos de esa empresa y pulsa **Guardar**. La aceptación es por proveedor.
4. Pulsa **Usar … en el botón IA** para elegir el proveedor activo. **Quitar clave** borra la clave.

[[IMG config-ia.png|Configuración IA en CaseReady Local (claves de prueba, nunca se muestran).]]

Las claves se guardan en un archivo que solo tu usuario de la Mac puede leer y nunca se envían a la página.

**Papelera del expediente:** en Local, **Eliminar documento** (o **Eliminar D3 (copia)** desde Duplicados) pide una segunda confirmación y mueve el documento a la papelera, al final de **Documentos**. **Recuperar** lo devuelve con su aprobación u observación.

**Lecciones en Local:** la subpestaña **Configuración › Lecciones** funciona como en el capítulo 6; las señales y lecciones de Local se quedan en la Mac hasta que las exportes.

**Mociones y citas en Local:** la pestaña **Mociones y citas** revisa los escritos guardados en la Mac (capítulo 5), con las mismas tarjetas de **Tipo de revisión** y el botón **Continuar a corroborar información**. Solo consulta ecfr.gov con el número de cada norma; el texto no sale de la Mac. El cotejo de datos usa los documentos guardados en la Mac y, si lo pides, Ollama. **Corroborar información** muestra también los puntos de la revisión de moción más reciente.

**Páginas en blanco en Local:** con el lector de PDF actualizado, una página sin texto queda marcada «sin texto legible» y no detiene la lectura. La lectura de manuscritos con IA es solo del portal en línea.

**Fases del expediente en Local**

La pestaña **Fases** muestra las mismas 7 fases del portal en línea, y cada tarjeta de **Expedientes** las resume.

1. **Documentos recibidos**, **Documentos aprobados** y **Análisis documental** se marcan solas con lo que ya hay en la Mac. Las demás las marcas con **Marcar**; al marcar una fase, las anteriores quedan completas.
2. **Desmarcar** quita esa fase y las siguientes que marcaste a mano.
3. **Avisar al cliente** abre un borrador de correo en tu app de correo, con la fase alcanzada y la lista de fases, en el idioma elegido con ES / EN. CaseReady Local no envía nada: tú revisas y envías el correo.

[[IMG local-fases.png|Pestaña Fases en CaseReady Local (datos de prueba).]]

## 9. Configuración, administración y solución de problemas

**Reglas de presentación de formularios**

1. En **Cotejo de formulario**, busca la tabla **Reglas de presentación de formularios**.
2. Pulsa **Editar** en el formulario. Escribe las ediciones aceptadas (MM/DD/AA, separadas por comas), la tasa vigente y la página oficial de origen (uscis.gov, federalregister.gov o justice.gov).
3. Pulsa **Guardar y marcar como verificadas hoy**. Las reglas se marcan como desactualizadas a los 30 días: vuelve a verificarlas en uscis.gov.

**Configuración (portal en línea)**

El módulo **Configuración** agrupa dos subpestañas:

- **Configuración IA:** muestra, solo para consulta, si el análisis con IA está activado, el proveedor (Claude), el modelo, si se permiten documentos reales y el presupuesto mensual. La clave y el modelo se cambian en la configuración privada del servidor, nunca desde el navegador.
- **Lecciones:** las lecciones de la firma (capítulo 6).

[[IMG config-portal.png|Configuración del portal en línea: subpestaña Configuración IA, solo lectura (datos de prueba).]]

**Administración general (portal en línea)**

- **Revisores:** da o quita acceso por correo y asigna expedientes.
- **Presupuesto de IA:** el servidor limita el gasto mensual de IA y reserva el costo máximo antes de cada llamada. Si el plan supera el presupuesto, no se envía nada.
- **Seguridad:** solo cuentas de Google autorizadas; el cliente no ve el cotejo ni las notas internas; cada acción queda en la auditoría; la base se respalda antes de cada actualización del servidor.

**Envío de correos (CaseReady Mailer)**

Los avisos salen por el Apps Script **CaseReady Mailer** de info@preparadordeformularios.com. El servidor firma cada envío con una clave compartida y el script rechaza cualquier solicitud sin firma válida.

- La clave está guardada en el servidor y en la propiedad `MAIL_SECRET` del script. No la compartas.
- Si cambias el script, vuelve a implementarlo como **Aplicación web** (Ejecutar como: yo · Acceso: cualquiera). Si la URL cambia, hay que conectarla de nuevo en el servidor.
- Si un correo falla, aparece como **Error** en el registro de correos; usa **Reintentar correos pendientes**.

**Solución de problemas**

| Síntoma | Causa probable | Solución |
| --- | --- | --- |
| La columna Planilla sale casi vacía | Se eligió como planilla un documento que no es el formulario llenado | Crea un cotejo nuevo con el formulario como planilla; borra el anterior con **Eliminar este cotejo** |
| «El texto supera el límite» | El lote pasa de 300 KB o 100 páginas, o un PDF de 50 páginas | Quita documentos o divide el análisis |
| «Tu sesión expiró. Recarga la página…» | Venció el inicio de sesión de Google | Recarga la página y vuelve a entrar; no se perdió ningún dato |
| «El servidor se está actualizando o no respondió…» | Se instalaba una versión nueva del portal | Espera unos segundos y repite la acción; no se perdió ningún dato |
| Una página dice «sin texto legible» | Es una página en blanco, de firmas o una imagen sin texto | Revisa esa página en el original; si es manuscrita, vuelve a cargar el documento con **Documento manuscrito** |
| La lectura de un manuscrito tarda | Claude transcribe página por página | Espera con la página abierta; cada página cuenta en el presupuesto de IA |
| El análisis con Ollama parece detenido | Expediente grande para la memoria de la Mac | **Cancelar** y usar **Analizar con IA** |
| El botón IA está gris | Ningún proveedor tiene clave y aceptación | Configúralo en **Configuración › Configuración IA** |
| Un archivo .command no abre | macOS bloquea archivos descargados | **Configuración del Sistema › Privacidad y seguridad › Abrir de todos modos** |
| No se lee el número A de un PDF | El PDF es una imagen escaneada | Revisa el texto OCR y escribe el valor a mano |
| Una cita sale «Sin verificar» | eCFR no respondió en ese momento | Repite la revisión más tarde; las demás citas no se ven afectadas |
| Una lección no se aplica | Sigue Propuesta o está retirada | Apruébala; revisa la lista de Aprobadas |
| Importar dice «no es una exportación de lecciones» | El archivo no es una exportación de lecciones o se modificó | Vuelve a exportar desde la otra edición e importa ese archivo sin cambios |
| El plazo de la moción no aparece | Falta la fecha de la decisión | Escribe la fecha y vuelve a pulsar **Revisar** |
