## 1. Qué es CaseReady

CaseReady by formspreparer.com organiza los documentos de un expediente de inmigración, compara los formularios con los documentos de identidad prepara un borrador de revisión con citas literales y verifica las citas legales de mociones y escritos contra sus fuentes oficiales, con avisos diarios de precedentes y decisiones nuevas. No da asesoría legal: todo informe es un borrador hasta que una persona lo revisa y lo aprueba.

Hay dos ediciones con la misma imagen (barra lateral oscura, acentos dorados y el logotipo CaseReady):

| Edición | Dónde corre | Para quién | IA disponible |
| --- | --- | --- | --- |
| Portal en línea | formspreparer.com/caseready | Administradores, preparadores, revisores y clientes | Claude (Anthropic), solo con autorización |
| CaseReady Local | La Mac del preparador (http://127.0.0.1:3217) | Uso personal del preparador | Claude (recomendado) u Ollama en la Mac; también Gemini o ChatGPT con el botón IA |

El portal en línea sirve a la vez para la **Revisión por caso** (el servicio que hace el equipo de Forms Preparer, en dos niveles: exprés US$99 y completa US$249) y para **CaseReady Equipo**, la suscripción por usuario para firmas. Cada firma trabaja en su propio espacio y solo ve sus datos. Lo propio de las firmas (equipo, invitaciones, marca, suscripción y acceso de soporte) está en el **Manual de CaseReady Equipo**.

**Niveles de la revisión por caso** (desde la v18.29). Al pagar se elige el nivel, y el expediente lo muestra con sus límites, para el cliente y para el equipo:

| Nivel | Precio | Alcance y límites |
|---|---|---|
| Exprés | US$99 | Un formulario de USCIS con sus documentos de identidad y pruebas, hasta 20 páginas. Cotejo de datos, edición y tasa vigentes, alertas, pruebas que faltan y duplicados. No incluye escritos ni mociones ante la corte. |
| Completa | US$249 | Hasta 4 formularios relacionados, o un escrito o moción ante la corte o la BIA con sus anexos, hasta 50 páginas. Todo lo de la exprés, más el cotejo entre formularios y la verificación de citas y mociones. |

En los dos: informe en 48 horas desde que el expediente está completo y pago no reembolsable. Lo que pasa de 50 páginas o de 4 formularios se cotiza antes de empezar.

*Ejemplo (datos ficticios).* Ana Ejemplo Prueba paga la completa para un I-130, I-130A, I-485 e I-864 de 38 páginas. Su expediente se llama «CaseReady · Revisión completa» y, bajo el título, dice «Revisión completa · US$249» con su alcance. Si hubiera pagado la exprés para esos cuatro formularios, el equipo le avisa que pasa del límite antes de empezar.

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

- **Barra lateral:** Expedientes, Documentos y Drive, Análisis, Cotejo de formulario, Mociones y citas, Corroborar información, Revisión y entrega, Novedades, Equipo, Suscripción (firmas suscritas) o Firmas (administración de la plataforma), Configuración, Revisores y Administración general.
- **Cabecera:** el selector de idioma **ES / EN** cambia la interfaz, los mensajes de cada revisión (alertas, citas, plazos y datos) y el idioma de los nuevos análisis; no traduce informes ya guardados ni el texto de los documentos.
- **Indicadores:** expedientes, entregas pendientes, informes disponibles y documentos aprobados.
- **Expediente activo:** el recuadro dorado indica con qué expediente trabajas. Usa **Cambiar expediente** antes de cargar documentos de otro cliente.

[[IMG es-u-portal.png|Pantalla principal del portal con un expediente abierto (datos ficticios).]]

**Barra de progreso**

Mientras el sistema procesa algo que tarda (leer documentos o archivos de Drive, analizar, cotejar, revisar una moción o la revisión previa), aparece una barra arriba del área de trabajo con el tiempo transcurrido. Cuando hay varios archivos muestra también el porcentaje, el archivo en curso y su nombre; en el resto de las fases la barra se mueve sin porcentaje. Sigue visible si cambias de pestaña y desaparece al terminar. CaseReady Local tiene la misma barra.

[[IMG es-u-progress.png|Barra de progreso al leer dos documentos de prueba.]]

**Abrir un expediente**

1. Ve a **Expedientes**, o pulsa **Cambiar expediente** en el recuadro **Expediente activo**: la página baja hasta la lista y deja el cursor en **Buscar expediente**. Cada contratación aparece con su código (por ejemplo, CR-E3FE1BF9), el correo del cliente y sus 7 fases numeradas.
2. Escribe parte del nombre, del correo o de la referencia para filtrar, y pulsa **Abrir documentos y análisis**.
3. Comprueba en la parte superior que la contratación seleccionada es la correcta.

**Fases en la lista.** Cada tarjeta muestra las 7 fases con su número: las completadas en verde con una marca ✓, la fase en curso en amarillo y, debajo, «Fase 4 de 7 · Análisis documental» (o «Todas las fases completadas»). Con la página en inglés, los títulos que empiezan por «Chequeo de citas» se muestran como «Citation check»; el nombre del cliente no se traduce.

[[IMG es-u-fases-lista.png|Fases numeradas en las tarjetas de la lista de expedientes (casos ficticios).]]

**Si la sesión caduca.** Cuando vence el inicio de sesión de Google, aparece arriba una franja amarilla: «Tu sesión expiró. Recarga la página para volver a entrar.», con el botón **Recargar**. Sin conexión a internet, la franja dice «Sin conexión a internet…» y se quita sola cuando vuelve la conexión. No se pierde ningún dato guardado.

## 3. Documentos y Drive

Los documentos se cargan como un **lote** del expediente. La extracción de texto y el OCR se hacen en el servidor, sin IA; el archivo original temporal se elimina tras la lectura.

1. En **Documentos y Drive**, pulsa **Nuevo lote de documentos reales**.
2. Carga PDF, PNG o JPEG con **Cargar PDF, PNG o JPEG**, o impórtalos desde la **carpeta privada del expediente** en Google Drive. Desde la v18.28, la carpeta de Drive solo existe en los expedientes de Forms Preparer (la revisión por caso); las firmas de CaseReady Equipo cargan los documentos directamente, y sus datos no pasan por el Drive de otra firma.
3. Revisa el texto de cada página. Las páginas marcadas **OCR: cotejo obligatorio** vienen de una imagen: compáralas con el original. Desde la v17.76 las páginas escaneadas se leen a 300 ppp y terminan con la marca «[Texto leído por OCR · confianza N %]», la confianza media que da el lector de texto. En el cotejo de datos, cada dato que sale de una de esas páginas lleva la etiqueta **OCR**, y si solo difiere en una página escaneada queda **Revisar** (puede ser un error de lectura), no **No coincide**. La confianza es de toda la página: un número suelto (un importe, un dígito del número A) puede estar mal aunque la confianza sea alta, así que confirma los datos importantes en el original.
**Traducciones en Drive** (desde la v18.28). CaseReady lee también la subcarpeta **Traducciones** de la carpeta del cliente (la de **Condiciones del país** sigue sin leerse). Lo que se importa desde ahí lleva «Traducción ·» delante del nombre, para que la revisión previa cuente la traducción.

*Ejemplo (datos ficticios).* El cliente sube el acta de nacimiento en español a **Biográficos** y su traducción certificada a **Traducciones**, con el nombre «acta_en.pdf». Al importar las dos, el lote muestra «Traducción · acta_en.pdf» y la revisión previa ya no avisa de «Documentos en español sin certificado de traducción»: solo pide confirmar que la traducción cubre el acta.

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

**Archivos con varios documentos** (desde la v18.27). CaseReady funciona mejor con un documento por archivo: así coteja el formulario con cada prueba, ve qué documentos en español no tienen traducción y detecta copias repetidas. Si un archivo del lote trae varios documentos (un escrito con sus anexos o pruebas escaneadas juntas), aparece la tarjeta **Archivos con varios documentos** con la propuesta: qué documentos encontró y en qué páginas.

- CaseReady reconoce las portadas «EXHIBIT A», «Tab 3» o «Anexo B» y los documentos con encabezado conocido: NTA, pasaporte, I-94, actas de nacimiento, órdenes del juez, avisos de audiencia, declaraciones, avisos I-797, EOIR-28 y EOIR-33. Un documento sin portada ni encabezado conocido (un contrato, una carta) queda con la parte anterior: ponle una portada «EXHIBIT» o súbelo aparte.
- **Separar en N documentos** reemplaza el archivo por sus partes, cada una con su título y sus páginas. No se separa nada sin pulsarlo, para no partir un formulario largo por error.
- En línea, las partes entran en el lote (hasta 12 documentos). En Local, el archivo original va a la papelera del expediente y se puede recuperar.

*Ejemplo (datos ficticios).* Expediente_FICTICIO.pdf trae un I-131 (p. 1), el pasaporte (p. 2) y el acta de nacimiento (p. 3). Sin separar, no hay un documento aparte con el que cotejar el I-131. Tras **Separar en 3 documentos**, el cotejo marca **No coincide** la fecha de nacimiento: 03/15/1990 en el I-131 frente a 14/03/1990 en el pasaporte y el acta.

[[IMG es-u-separar.png|Tarjeta «Archivos con varios documentos» con la propuesta para un archivo ficticio.]]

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
| I-907 · Procesamiento prémium | Número A, nombre y apellidos, y recibo del caso relacionado |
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

La IA del cotejo (completar vacíos y revisar datos) usa Claude Sonnet y pide autorización cada vez. Si aparece «La revisión con IA no está disponible por ahora. Avisa a Forms Preparer.», la firma llegó al uso de IA del mes: el cotejo con reglas sigue funcionando y no se envió nada.

**El cotejo también vigila el formulario.** Cada caso con un cotejo guardado queda vigilado en **Novedades** por su formulario (I-589, I-485, I-130, I-131, N-400…). Cuando USCIS publica una alerta o un cambio de ese formulario (una edición nueva, una tasa, una dirección de envío), el caso recibe un aviso «Revisar» con la línea **Qué hacer: Comprueba que el caso use la edición, la tasa y las instrucciones vigentes del formulario antes de presentar.** No hace falta hacer nada: basta con guardar el cotejo. Si el caso ya se presentó, pulsa **Dejar de vigilar** en **Novedades › Casos que vigila**.

[[IMG es-u-news-formulario.png|Aviso de Novedades para un caso con cotejo de I-589: USCIS publicó una edición nueva del formulario (datos ficticios).]]

**Revisión previa a la presentación**

Bajo el cotejo aparece una lista de control: campos obligatorios vacíos, pasaporte vencido o por vencer, edición del formulario y tasa según las reglas guardadas, pruebas que faltan, firmas y confirmaciones manuales. Resuelve las alertas altas y marca las confirmaciones antes de presentar.

**Reglas de presentación**

Cada formulario guarda sus ediciones aceptadas, la tasa vigente, la página oficial de USCIS de donde salen y la fecha en que se verificaron. La revisión avisa **«Reglas de presentación sin configurar»** si faltan, **«desactualizadas»** si tienen más de 30 días y da una alerta alta si la planilla usa una edición que no está en la lista. Antes de presentar, confirma siempre la página del formulario en uscis.gov.

| Formulario | Ediciones aceptadas | Tasa (G-1055, verificada el 8 de diciembre de 2026) |
| --- | --- | --- |
| I-130 | 04/01/24 | $675 en papel / $625 en línea |
| I-130A | 04/01/24 | Sin tasa propia; va con el I-130 |
| I-131 | 04/22/26 | Permiso de viaje: $630 en papel; $580 en línea con I-485 pendiente |
| I-485 | 09/18/26 | $1,440 en papel / $1,390 en línea; menor de 14 con un padre $950 / $900 |
| I-589 | 07/28/26 | $100 + tasa anual de asilo si el caso sigue pendiente |
| I-693 | 01/20/25 (la 03/09/23 solo si el médico firmó hasta el 2/7/2025) | $0 a USCIS; el cirujano civil cobra aparte |
| I-907 | 04/01/24 | Según el formulario principal: I-129 $2,965 ($1,780 si es H-2B o R); I-140 $2,965; I-539 (F, M, J) $2,075; I-765 (OPT) $1,780; pago aparte |
| I-765 | 08/21/25 (la 09/15/26 no se acepta) | $520 en papel / $470 en línea; asilo (c)(8) inicial $0 + $570 adicional |
| I-864 e I-864A | 08/24/26 | $0 ante USCIS |
| N-400 | 01/30/26 (la 01/20/25 solo hasta el 18/1/2027) | $760 en papel / $710 en línea; reducida $380 solo en papel |

**Alertas propias de cada formulario**

| Formulario | Alerta | Nivel |
| --- | --- | --- |
| I-131 | Permiso de viaje: desde *Matter of Delcarmen-Lara* (BIA 2026) salir con un I-512L cuenta como salida para la inadmisibilidad de 3 o 10 años; lo valora el abogado | Alta |
| I-485 | Direcciones de envío nuevas desde el 1/12/2026 (plazo de gracia con matasellos hasta el 4/1/2027); el I-765 y el I-131 pagan aparte | Media / Info |
| I-693 | Debe ir en el mismo paquete que el I-485; sobre sellado del cirujano civil (en línea: guardar original y sobre); edición 03/09/23 según la fecha de firma | Alta / Media |
| I-907 | Formulario principal o recibo I-797 en el lote; I-765 solo OPT (c)(3)(A)/(B)/(C) e I-539 solo a F, M o J; «N/A» o «None» en el nombre o apellido obligatorio (no en el segundo nombre, el contacto de la empresa ni el intérprete); un solo I-907 por formulario; dirección nueva desde el 1/12/2026 | Alta / Media |
| I-765 | Edición 09/15/26 no aceptada; asilo (c)(8): 150 días de I-589 pendiente y tarifa adicional de $570 en pago separado; direcciones nuevas | Alta / Media |
| N-400 | Edición nueva 01/30/26 (pide usuarios de redes sociales de los últimos 5 años); desde el 19/1/2027 solo esa edición. Parte 10 y tarifa (completa, reducida o exención); la reducción y la exención solo en papel; se puede presentar 90 días antes de cumplir la residencia | Media / Info |

*Ejemplo (datos ficticios).* El lote de Lucía Modelo trae un I-907 y un I-765 con categoría (c)(8). La revisión previa marca en alta «I-765 posiblemente no elegible para prémium»: el procesamiento prémium del I-765 solo existe para OPT y STEM OPT, categorías (c)(3)(A), (B) y (C). Si el I-765 fuera (c)(3)(B), mostraría la tasa del I-907 con el I-765 ($1,780) y el plazo de 30 días hábiles.

*Ejemplo (datos ficticios).* El lote de Ana Modelo trae un I-907 para un I-140 EB-2 NIW (E21) y su recibo I-797 escaneado. El I-907 dice «N/A» en el segundo nombre y en el contacto de la empresa: eso es correcto y no da alerta. La revisión reconoce el recibo aunque el escaneo lea «1-140», muestra la tasa de $2,965 con el plazo de 45 días hábiles y solo avisa en alta si falta la fecha junto a «Requestor's Signature».

En los PDF rellenables, el cotejo toma cada dato de lo escrito en su casilla: si debajo de «Given Name» está impreso «Middle Name», el nombre sale igual de la casilla (ANA, no «Middle Name»). Se saltan los «N/A» y las casillas del segundo nombre, el intérprete y el contacto de la empresa. El número A escrito con una casilla por dígito («A- 1 2 3 4 5 6 7 8 9», como en el I-140) también se lee.

**Instrucciones de llenado de uscis.gov**

Además de las reglas de presentación, la revisión previa aplica las instrucciones oficiales de cada formulario, con la página y la sección de donde sale cada alerta y la fecha en que se leyeron en uscis.gov:

| Formulario | Qué revisa según sus instrucciones |
| --- | --- |
| I-130 (04/01/24) | Páginas de ediciones mezcladas, certificado de traducción completo, declaraciones de terceros sobre la buena fe del matrimonio |
| I-485 (09/18/26) | Hojas adicionales con nombre y número A, registros policiales o judiciales en copia certificada, I-693 en el mismo paquete y reglas por categoría: K-1 (acta de matrimonio dentro de 90 días de la admisión), asilado y refugiado (un año de presencia física) y Ley de Ajuste Cubano (sin Suplemento A ni certificados de la policía local) |
| I-589 (07/28/26) | Respuestas en inglés, sin fotografías ni copias adicionales por correo, dirección de residencia completa (Parte A.I, pregunta 8) y anexos a los que remite el formulario |

La edición, las páginas y la sección citadas se confirman en uscis.gov antes de presentar; si USCIS cambia una instrucción, la regla se actualiza el día del cambio.

**I-589 rellenable:** cuando el PDF tiene campos con nombres genéricos, CaseReady lee por su posición la dirección actual, la fecha de la última entrada, el I-94 y el número de pasaporte. Revisa estos valores con su cita. Se lee igual si marcas el mismo I-589 como documento de comparación.

**Dirección con un contrato de alquiler:** la dirección del inmueble («Premises», «Property address», «Dirección del inmueble») cuenta como dirección actual. Ejemplo: la planilla dice «4521 Palm Grove Ln, Tampa, FL 33610» y el contrato, «Premises: 4521 Palm Grove Ln, Tampa, FL 33610»: la fila queda **Coincide**. Comparar el I-589 consigo mismo siempre coincide; para corroborar la dirección usa otro documento (contrato, factura, EOIR-33).

[[IMG es-u-cotejo-i589-doc.png|Cotejo del I-589 con el mismo I-589 y un contrato de alquiler: la dirección actual coincide en las tres columnas (datos ficticios).]]

## 5. Mociones y control de citas

La pestaña **Mociones y citas** revisa escritos legales del expediente: mociones ante la corte de inmigración o la BIA, declaraciones suplementarias, cartas y otros escritos. Comprueba que las normas citadas existan y digan lo que el escrito afirma, y en una moción revisa además la forma, el contenido mínimo y el plazo. No valora el fondo ni la estrategia: eso corresponde al abogado responsable.

1. Carga el escrito en el lote de documentos (PDF o imagen), como cualquier otro documento.
2. Abre **Mociones y citas** y elige el **Documento**. CaseReady propone el que tenga «moción», «motion» o «suplementaria» en el nombre.
3. Elige el **Tipo de revisión** pulsando una de las dos tarjetas: **Moción** (revisa forma, contenido mínimo, plazo y citas) o **Solo citas** (declaración suplementaria, escrito o carta).

[[IMG es-u-mode.png|Tarjetas de «Tipo de revisión».]]

4. En una moción, elige el **Tipo de moción** (desde la v18.21 CaseReady lo propone al elegir el documento, por su título y su primera página; compruébalo) y escribe la fecha que pide el formulario (por ejemplo, la fecha de la orden administrativa final). En **Representación** deja **Detectar en el escrito** o marca **Pro se (sin abogado)** o **Con abogado o representante**.
5. Deja marcada la casilla **Cotejar los datos del escrito** (viene marcada) y pulsa **Revisar citas y moción**. El resultado queda guardado en **Revisiones guardadas** y se puede eliminar.
6. Al final del resultado aparece **Siguiente paso: corroborar información**. Pulsa **Continuar a corroborar información** para registrar la fuente con la que confirmas cada requisito que falta, cada cita que no se pudo verificar y cada dato que no coincide (capítulo 7).

**Control de citas**

CaseReady verifica cada cita contra su fuente oficial. Solo se consulta el número de la norma o la cita; el texto del escrito no sale del servidor ni de la Mac. Cada cita muestra su estado, la explicación y un enlace para leerla en la fuente.

| Tipo de cita | Fuente | Actualización |
| --- | --- | --- |
| Reglamentos (8 C.F.R. y otros títulos) | eCFR (ecfr.gov), versión vigente | En cada revisión |
| Ley: INA y 8 U.S.C. | Texto oficial del Título 8 (Office of the Law Revision Counsel); enlace de lectura en GovInfo | Cada día |
| Precedentes de la BIA y del AG (Matter of…, I&N Dec.) | Índice oficial de decisiones de EOIR (tomos 8 en adelante), con revocaciones y modificaciones | Cada día |
| Casos federales (U.S., F.3d, F.4th, F. Supp.…) | Índice propio de más de 2 millones de casos federales, hecho con los archivos públicos de CourtListener | Cada semana |
| Señales de los circuitos | Decisiones de los tribunales federales de apelación en GovInfo que rechazan o cuestionan un precedente de la BIA | Cada día |

| Estado | Significado | Qué hacer |
| --- | --- | --- |
| Verificada en eCFR / en el U.S. Code / en EOIR / en el índice federal (verde) | La cita existe con ese número, párrafo y nombre; un texto citado aparece en la versión vigente; un precedente no consta como revocado | Nada; en un precedente, revisa igualmente su historial en los tribunales federales |
| Párrafo no encontrado (rojo) | La sección existe, pero no tiene el párrafo citado, por ejemplo (b)(9) | Corrige el párrafo en el escrito |
| Texto citado no coincide (rojo) | Las palabras entre comillas no aparecen en la sección vigente | Copia el texto exacto de la fuente |
| No existe / Sección derogada (rojo) | La norma, el precedente o el caso no existen, o la sección ya no está vigente | Revisa la cita con el abogado |
| INA y 8 U.S.C. no coinciden (rojo) | El escrito empareja una sección del INA con una de 8 U.S.C. que no le corresponde | Corrige una de las dos |
| El nombre no coincide (rojo) | La cita existe, pero corresponde a otra decisión o a otro caso | Revisa el nombre y el número |
| Revocada o modificada (rojo) | EOIR indica que una decisión posterior la revocó o modificó (no cuenta si esa revocación se dejó sin efecto) | Cita la decisión vigente |
| Revisar: un circuito la cuestionó (ámbar) | Un tribunal federal de apelación rechazó o cuestionó el precedente; se muestra la frase y el enlace | Lee la decisión: obliga en su circuito y conviene revisarla en los demás |
| Verificar en fuente oficial (ámbar) | Leyes fuera del Título 8 (por ejemplo, 28 U.S.C.) o citas que CaseReady no cubre | Verifícalas en la fuente oficial |
| Sin verificar (ámbar) | La fuente no respondió, o el tomo federal es muy reciente para el índice | Repite la revisión más tarde |

Las señales de los circuitos son avisos para revisar, no un citador completo: CaseReady no sustituye la revisión del historial de un caso en Westlaw o Lexis.

[[IMG mociones-citas.png|Citas de una moción de prueba: dos verificadas, una con párrafo inexistente y tres para verificación manual.]]

**Texto resaltado de cada cita.** Debajo de la explicación de cada cita, **Ver el texto resaltado** muestra:

- **En el escrito:** la frase donde va la cita, con la cita en amarillo y el texto entre comillas subrayado.
- **Texto citado:** lo que no aparece en el texto oficial va en rojo. Si todo aparece, lo indica.
- **Texto oficial vigente:** el pasaje de eCFR o del Título 8 del U.S. Code, con las palabras que coinciden en verde. Si el escrito no cita texto entre comillas, se muestra el párrafo citado.

[[IMG es-u-citas-resaltado.png|Texto resaltado en una moción ficticia (texto oficial real de 8 C.F.R. § 1003.23(b)(4)(ii)): en la segunda cita, «Board» va en rojo porque el reglamento dice «immigration judge».]]

Por ahora el texto resaltado cubre eCFR y el Título 8; los precedentes de la BIA y los casos federales muestran solo su verificación. Las revisiones guardadas antes del 25 de diciembre de 2026 no lo tienen: vuelve a revisar el escrito.

**Revisión de mociones**

Tipos disponibles: reabrir y reconsiderar ante la corte de inmigración, **reabrir una orden en ausencia**, reabrir y reconsiderar ante la BIA, aplazamiento (continuance), cambio de sede (venue), **consignar el pago de la tarifa de asilo**, **consignar pruebas y documentos** y otra moción.

**Moción para reabrir una orden en ausencia.** CaseReady detecta el motivo que alega el escrito y aplica sus reglas (INA § 240(b)(5)(C); 8 C.F.R. § 1003.23(b)(4)(ii)). Un motivo cuenta si el escrito lo alega, no si solo lo menciona al explicar la norma.

| Motivo | Plazo | Tasa |
| --- | --- | --- |
| Falta de notificación o custodia | Sin plazo: en cualquier momento | No lleva (8 C.F.R. § 1003.24(b)(2)(v); EOIR PM 25-36). Si el escrito incluye un pago, queda **Revisar** para confirmar si era necesario |
| Circunstancias excepcionales | 180 días desde la orden | Sí lleva: $1,095 desde el 1 de octubre de 2026 (Federal Register) |

- No pide «hechos nuevos» ni «por qué la prueba no pudo presentarse antes». Revisa la dirección a la que se envió la notificación, la mención de la suspensión automática de la deportación y la portada con el título «MOTION TO REOPEN AN IN ABSENTIA ORDER» (Manual de la Corte de Inmigración, cap. 4.9).
- Solo se permite una moción de este tipo.
- Si eliges **Reabrir** para un escrito que pide reabrir una orden en ausencia, CaseReady aplica este tipo y lo avisa en la fila **Tipo de moción**.
- **Solicitud de alivio:** solo cuentan los formularios de alivio (I-589, I-485, EOIR-42A/B…), no el EOIR-33 ni el recibo de pago. Si no hay ninguna, queda para confirmar.

**Moción para consignar el pago de la tarifa de asilo** (desde la v18.10). Pagar en el portal de EOIR no presenta nada en el expediente: esta moción lleva la prueba de pago al juez. CaseReady revisa:

| Requisito | Qué busca | Fuente |
| --- | --- | --- |
| Prueba de pago | El recibo del portal de EOIR («Transaction Notification») con el Payment Tracking ID | 8 C.F.R. § 1103.7(a)(1); § 1003.31(g) |
| Tipo de tarifa | Anual (AAF) o inicial de la I-589 | 8 U.S.C. §§ 1802 y 1808 |
| Monto pagado | $100 (inicial); $102 (anual, año fiscal 2026) o $105 (anual, desde el 1 de octubre de 2026). Otro monto queda **Revisar**; si la orden fija un monto, manda la orden | 91 Fed. Reg. 61447 |
| Fecha del pago y número A | La fecha del pago y un solo número A en el escrito y el recibo. Con varios números A, **Revisar**: con I-589 separadas, cada una necesita su pago | Preguntas frecuentes del portal de EOIR |
| Orden del juez | La orden con su fecha y los plazos para pagar y para presentar la prueba (pueden ser distintos). Si no hay orden, es una presentación voluntaria | 8 C.F.R. § 1003.31(h) |

Además avisa con **Revisar** o **Falta** si el escrito:
- menciona un **pago a USCIS** (en un caso ante la corte se paga en EOIR: pide acreditarlo o un plazo para pagar en EOIR);
- habla de un **pago o presentación tardía**: pide la causa justificada con una declaración y que reconozca *Matter of L-F-R-*, 29 I&N Dec. 787 (BIA 2026);
- incluye una **solicitud de exención** (la tarifa de asilo no la admite, 8 U.S.C. § 1808(d));
- dice que el juez **ya pretermitió o dio por abandonado el asilo**: esta moción no basta y lo debe evaluar el abogado de inmediato (reconsiderar, reabrir o apelar en 30 días). Mencionarlo como riesgo («if the fee is not paid…») no cuenta.

La moción en sí no lleva tasa de presentación. Por eso la fila de la tasa queda **Presente** cuando encuentra el recibo del pago de la tarifa de asilo («Pago de la tarifa de asilo acreditado en el escrito»), y **Falta** si no lo encuentra (desde la v18.12). La fecha del pago se reconoce también antes del verbo («On December 10, 2026, Respondent paid…»), y si el escrito dice que no hay orden del juez, esa fila queda **No aplica: presentación voluntaria**.

*Ejemplo (datos ficticios).* Ana Ejemplo Prueba, pro se, debía pagar y presentar la prueba antes del 2 de diciembre de 2026; pagó $105 el 10 de diciembre porque estuvo hospitalizada. CaseReady encuentra el recibo, el tipo de tarifa, el monto, la fecha, el número A y la orden; marca **Falta** la causa justificada con declaración y **Revisar** la mención de *Matter of L-F-R-*.

[[IMG es-u-consignar-pago.png|Moción ficticia para consignar el pago de la tarifa anual de asilo hecho tarde: requisitos presentes, falta la causa justificada y queda por revisar Matter of L-F-R-.]]

**Moción para consignar pruebas y documentos** (desde la v18.10). Para un paquete de pruebas o una prueba adicional antes de la audiencia. CaseReady revisa:

| Requisito | Qué busca | Fuente |
| --- | --- | --- |
| Audiencia | Tipo, fecha y hora de la audiencia en la portada | EOIR Policy Manual, Parte II, cap. 2.3 |
| Índice y tabs | Índice de pruebas con el número de página de cada documento y pruebas separadas con tabs (A, B, C…) | Cap. 2.3 |
| Páginas numeradas | Número al pie en la mayoría de las páginas (si no, **Revisar**) | Cap. 2.3 |
| Propósito y admisión | Qué prueba cada documento y el pedido de aceptarlos en el expediente (si no, **Revisar**) | Cap. 2.1 y 2.3 |
| Traducción certificada | Si hay páginas en español, el certificado del traductor; si no lo encuentra, **Falta**. Sin páginas en otro idioma, **No aplica** | 8 C.F.R. § 1003.33 |
| Plazo antes de la audiencia | La corte debe **recibir** las pruebas al menos 30 días antes de la audiencia individual (15 antes de la master), salvo otro plazo del juez. Si ya no da tiempo, el escrito debe pedir aceptar la presentación tardía por causa justificada; si no lo pide, **Falta**. Sin fecha de audiencia, o con persona detenida (el plazo lo fija la corte), queda para confirmar | Cap. 2.1(b); 8 C.F.R. § 1003.31(h) |

La moción no lleva tasa de presentación: la fila de la tasa queda **No aplica**.

*Ejemplo (datos ficticios).* El 28 de diciembre de 2026 se revisa una moción con una declaración en español (Tab A) para una audiencia individual del 15 de enero de 2027. CaseReady encuentra la audiencia, el índice, los tabs y la numeración, y marca **Falta** en dos filas: la traducción certificada de la página en español y el pedido de aceptar la presentación tardía (quedan 18 días y el plazo general es 30).

[[IMG es-u-consignar-pruebas.png|Moción ficticia para consignar pruebas a 18 días de la audiencia individual: falta la traducción certificada y el pedido de aceptar la presentación tardía.]]

**Apelación ante la BIA (EOIR-26)** (desde la v18.21). Para apelar la decisión de un juez de inmigración. El plazo es de **30 días** desde la decisión oral o el envío de la decisión escrita, y cuenta la fecha en que la BIA la **recibe** (8 C.F.R. § 1003.38(b)). CaseReady revisa:

| Requisito | Qué busca | Fuente |
| --- | --- | --- |
| Formulario EOIR-26 | El «Notice of Appeal» (EOIR-26) | BIA Practice Manual, cap. 3.4 |
| Fecha de la decisión | La fecha de la decisión que se apela | Cap. 3.4(b)(4)(B) |
| Razones concretas | La exposición de razones (casilla 6 o una hoja aparte con nombre y número A). Si las razones son generales («el juez se equivocó»), **Revisar**: la BIA puede desestimar la apelación de forma sumaria | 8 C.F.R. § 1003.1(d)(2)(i)(A); cap. 3.4(b)(4)(D)-(E) |
| Escrito (brief) | Si dice que presentará o no un escrito aparte. Si promete uno y no lo presenta, puede desestimarse | Cap. 3.4(b)(4)(C) |
| Copia de la decisión | Recomendada (cap. 3.4(f)); si no aparece, **Verificar en fuente oficial** | Cap. 3.4(f) |
| Tasa | El recibo del portal de pagos de EOIR (**$1,060**) o el EOIR-26A | justice.gov/eoir (tipos de apelaciones y tasas); cap. 3.4(d) |
| Dónde se presenta | Ante la BIA, no ante la corte; si la portada habla de la corte, **Revisar** | Cap. 3.4(b)(2) |

Ante la BIA no se revisan la orden propuesta ni la posición del DHS.

Desde la v18.24, con el formulario EOIR-26 el propio formulario cuenta como portada y título, la firma se busca en el punto 9 y la dirección y el teléfono en el punto 10; la mención impresa del EOIR-27 ya no se marca, y si no indicas la fecha de la decisión se toma del punto 2. Desde la v18.25, la decisión del juez adjunta se reconoce por su encabezado («ORDER OF THE IMMIGRATION JUDGE»), también en páginas leídas por OCR.

*Ejemplo (datos ficticios).* Ana Ejemplo Prueba apela, pro se, una decisión del 1 de diciembre de 2026. CaseReady calcula el vencimiento el 31 de diciembre (**Urgente**), encuentra el EOIR-26 y la fecha, y marca **Revisar** en las razones («The Immigration Judge was wrong and denied my case» es demasiado general) y **Falta** en el escrito (brief) y en la tasa, cada una con su texto sugerido.

[[IMG es-u-apelacion-bia.png|Apelación ficticia ante la BIA: plazo de 30 días, razones demasiado generales y tasa sin recibo.]]

**Escrito (brief) ante la BIA** (desde la v18.25). Es el escrito que se presenta después del EOIR-26, según el calendario de escritos (briefing schedule) que envía la BIA. El plazo es de **21 días** desde el aviso del calendario; una prórroga suma 21 días y debe llegar a la BIA antes del vencimiento original, y si se decide no presentarlo se avisa por escrito con una portada «BRIEFING WAIVER» (BIA Practice Manual, cap. 4.7). CaseReady revisa:

| Requisito | Qué busca | Fuente |
| --- | --- | --- |
| Contenidos recomendados | Hechos y trámite, cuestiones planteadas, estándar de revisión, resumen del argumento, argumento y conclusión con el remedio. Si falta uno, **Revisar** (el Manual los recomienda, no los exige) | Cap. 4.6(c)(4) |
| Extensión | Cuerpo de 30 páginas como máximo, sin contar portada, índices, firma, certificado ni anexos; más largo necesita una «MOTION TO EXTEND PAGE LIMIT» | Cap. 4.6(b) |
| Número A | En la portada y abajo a la derecha de cada página | Cap. 4.6(c)(2) |
| Citas al expediente | «Tr. at», «I.J. at», «Exh.» | Cap. 4.6(c)(6) y (d) |
| Partes | Avisa si usa «appellant/appellee», que el Manual desaconseja | Cap. 4.6(c)(5) |
| Tasa | No aplica: el escrito no lleva tasa | Cap. 4.6(a) |

*Ejemplo (datos ficticios).* Un escrito de 7 páginas con el aviso del calendario del 15 de diciembre de 2026 vence el 5 de enero de 2027 (**Urgente**). Tiene hechos, cuestiones, estándar, argumento y conclusión, pero queda en **Revisar** el resumen del argumento, el número A (solo en la portada) y las citas al expediente, cada uno con su texto sugerido; además avisa de una página en blanco.

[[IMG es-u-brief-bia.png|Escrito ficticio ante la BIA: plazo de 21 días, contenidos recomendados y avisos de forma.]]

**Páginas sin texto legible** (desde la v18.25). En cualquier escrito, CaseReady avisa de las páginas que no tienen texto (escaneadas sin leer o en blanco) y de las leídas por OCR con menos del 60 % de confianza, para que nadie las dé por revisadas. Las páginas de pestaña («TAB A») no cuentan.

**Aplazamiento por petición I-130 pendiente** (desde la v18.21). Para pedir que se aplace la audiencia mientras USCIS decide una I-130. El juez solo lo concede por **causa justificada** (8 C.F.R. § 1003.29) y la valora con *Matter of L-A-B-R-*, 27 I&N Dec. 405 (A.G. 2018), y *Matter of Hashmi*, 24 I&N Dec. 785 (BIA 2009): sobre todo, la probabilidad de que se apruebe la I-130 y si eso cambiaría el resultado del caso. CaseReady revisa que el escrito exponga la causa justificada e identifique la audiencia, que traiga el recibo o la aprobación de la I-130 (I-797) y, como **Revisar** si no aparecen, la probabilidad de aprobación (prima facie), la elegibilidad para ajustar estatus, los factores de *L-A-B-R-* y *Hashmi* y los aplazamientos anteriores.

*Ejemplo (datos ficticios).* Un aplazamiento que solo dice «Please continue my case» queda con **Falta** en el recibo I-797 y **Revisar** en la probabilidad de aprobación, la elegibilidad para el ajuste y los factores; cada fila trae su párrafo sugerido en inglés.

- **Plazo:** CaseReady calcula el vencimiento con la regla de cada tipo (por ejemplo, 90 días para reabrir y 30 para reconsiderar ante la corte, según 8 C.F.R. § 1003.23(b)(1)) y lo marca **A tiempo**, **Urgente** (7 días o menos) o **Vencido**. Son días naturales desde la fecha indicada: puede haber excepciones o reglas especiales, que confirma el abogado.
- **Contenido mínimo:** por ejemplo, hechos nuevos y pruebas en una moción para reabrir, o errores de hecho o de derecho con autoridad pertinente en una moción para reconsiderar.
- **Forma:** número A, título, portada, orden propuesta (corte de inmigración), certificado de notificación y firma. La comparecencia del abogado (EOIR-28 / EOIR-27) y la tasa o la exención quedan como **Verificar en fuente oficial** si no aparecen en el escrito.
- **Posición del DHS** (desde la v18.13, corte de inmigración): el Manual de EOIR pide indicar en la moción la posición de la otra parte o lo que se hizo para conocerla (Parte II, cap. 4.2). Queda **Presente** si el escrito dice, por ejemplo, «DHS does not oppose this motion» o que se intentó contactar a OPLA; si no, **Revisar** (nunca «Falta»), para confirmarlo con el abogado si se omitió a propósito.
- **Anexos mencionados:** lista los «Exhibit», «Tab» o «Anexo» citados (una sola vez aunque un salto de línea los parta) para que compruebes que estén adjuntos.
- **Pro se:** si el escrito dice que la persona comparece sin abogado («pro se», «appearing pro se», «por derecho propio»), o lo marcas en **Representación**, la comparecencia EOIR-28 / EOIR-27 queda **No aplica** (EOIR Policy Manual, Parte I, cap. 5.3), y se revisan la **Firma del solicitante (pro se)** en el bloque «Respectfully submitted» y la **Dirección y teléfono de quien firma**. Se avisa si el escrito pro se menciona un EOIR-28, si el expediente muestra un abogado anterior o si marcaste «con abogado» y el escrito dice pro se.
- **Fechas:** compara la fecha de los certificados de traducción con la firma del documento traducido, la fecha de firma de cada declaración con los hechos que narra (una audiencia futura no cuenta como hecho pasado) y el año de la moción y del certificado de servicio con el año de presentación. Una fecha en blanco queda para completar al presentar.
- **EOIR-33 adjunto:** se lee por secciones: la dirección nueva es la actual y la anterior («My OLD/FORMER address») se coteja con la que consta ante la corte.
- **Normas de esta revisión:** las reglas en las que se basa la revisión también se verifican en eCFR cada vez, con su encabezado vigente.

**Texto sugerido para corregir** (desde la v18.16). Las filas en **Falta** o **Revisar** que tienen plantilla traen **Texto sugerido para corregirlo**: un borrador en inglés, como el escrito, con el nombre, el número A y la corte que se leen en el propio escrito; lo que no se sabe queda entre corchetes. **Copiar texto** lo copia para pegarlo en el Word. Hay plantillas para la orden propuesta, el certificado de notificación, la firma pro se, la posición del DHS, la causa justificada, *Matter of L-F-R-*, el índice de pruebas, el certificado de traducción, el pedido de aceptar pruebas tardías, los párrafos del pago de la tarifa de asilo, la portada de una orden en ausencia y otras. No usa IA: es un punto de partida que la persona revisa y adapta.

*Ejemplo (datos ficticios).* En la moción de pago tardío de Ana Ejemplo Prueba falta la causa justificada: la fila trae un párrafo «GOOD CAUSE FOR THE DELAY» con los motivos y las fechas entre corchetes.

[[IMG es-u-texto-sugerido.png|Fila «Explica la causa justificada del atraso» con su texto sugerido y el botón «Copiar texto» (datos ficticios).]]

**Ver solo lo pendiente y exportar a PDF** (desde la v18.18). Encima del resultado, **Ver solo lo pendiente** oculta lo que está bien (presente, no aplica, coincide o verificada) en la revisión de forma, el cotejo de datos y las citas; el cotejo de formularios tiene la misma casilla. **Exportar a PDF** abre el diálogo de impresión con solo el resultado (sin botones ni menús, con los textos sugeridos abiertos y un encabezado «Borrador no aprobado» con el escrito y la fecha): elige **Guardar como PDF**. Si está marcada **Ver solo lo pendiente**, el PDF lleva solo lo pendiente.

*Ejemplo (datos ficticios).* En la moción de pago de Ana Ejemplo Prueba, la revisión de forma pasa de 24 filas a 5 con la casilla marcada.

[[IMG es-u-pendientes.png|Revisión de una moción ficticia con «Ver solo lo pendiente» marcado y el botón «Exportar a PDF».]]

**Word con cambios controlados** (desde la v18.17). Debajo de la revisión, la sección **Word con cambios controlados** devuelve el Word del escrito con los textos sugeridos ya insertados como **cambios controlados** (autor «CaseReady»):

1. Marca los textos que quieres insertar (por defecto, todos).
2. Carga el Word (.docx) del escrito. Los PDF y los .doc antiguos no sirven.
3. Pulsa **Descargar Word con las correcciones** y abre la copia en Word: acepta o rechaza cada cambio en **Revisar**.

Los párrafos (causa justificada, posición del DHS, *Matter of L-F-R-*…) van antes de «Respectfully submitted»; la orden propuesta, el certificado de notificación, el índice y el certificado de traducción, al final, cada uno en página nueva; los textos de portada, después del título de la moción. Si el Word ya tiene firma, no se añade otra. No borra ni cambia nada del original, no usa IA y el Word no se guarda (en Local no sale de la Mac). En Word con cuadros de texto o tablas en la firma, revisa el formato.

*Ejemplo (datos ficticios).* Con la moción de pago tardío de Ana Ejemplo Prueba, la copia «… - con correcciones CaseReady.docx» trae tres párrafos insertados antes de la firma: la causa justificada, *Matter of L-F-R-* y la posición del DHS.

[[IMG es-u-word-cambios.png|Sección «Word con cambios controlados» con tres textos marcados y un Word de prueba cargado.]]

**Revisar todo el lote** (desde la v18.21). Si el lote tiene dos o más escritos, encima de «Revisiones guardadas» aparece **Revisar todo el lote (N escritos)**. CaseReady propone el tipo de cada escrito por su título y su primera página, sin IA; corrige el tipo si hace falta o desmarca los que no quieras revisar, y pulsa **Revisar N escritos** (en Local, **Revisar los escritos marcados**). Se revisan uno tras otro con la representación y el cotejo de datos elegidos arriba, y cada revisión queda en **Revisiones guardadas**. Las fechas de plazo no se piden: abre cada revisión con plazo e indícala.

*Ejemplo (datos ficticios).* En el expediente de prueba hay una moción para consignar el pago y otra para consignar pruebas: el lote las propone con sus tipos y las revisa en una sola pulsación («Lote revisado: 2 de 2 escritos»).

[[IMG es-u-lote.png|«Revisar todo el lote» con dos mociones ficticias y el tipo propuesto para cada una.]]

**Datos para el cambio de dirección (EOIR-33/IC y AR-11)** (desde la v18.21). Si el cotejo de datos encontró una dirección, debajo de la revisión aparece una tabla con los datos de los dos formularios y un botón **Copiar** para cada uno:

- **EOIR-33/IC** (corte de inmigración): nombre, número A, dirección nueva, dirección anterior y corte. Se presenta dentro de los **5 días hábiles** del cambio, uno por persona con caso en la corte, con copia a OPLA (8 C.F.R. § 1003.15(d)(2)), en Respondent Access, en el Case Portal de ECAS (abogados), por correo o en persona.
- **AR-11** (USCIS): nombre, número A, fecha de nacimiento, país de nacionalidad y las dos direcciones. Dentro de los **10 días** (INA § 265; 8 C.F.R. § 265.1), en la cuenta de USCIS o en uscis.gov/addresschange. El AR-11 no cambia la dirección en la corte.

Cada dato muestra de dónde sale (el escrito o un documento, con su página). Lo que no aparece queda en **Falta** y lo que no coincide con otro documento, en **Revisar**. CaseReady no rellena ni presenta los formularios: los datos se copian en el formulario oficial. Si hay varias personas, recuerda presentar un formulario para cada una.

*Ejemplo (datos ficticios).* En la moción de pago de Ana Ejemplo Prueba, la dirección nueva sale de la I-589 (p. 1); la dirección anterior, la fecha de nacimiento y la nacionalidad quedan en **Falta**, y el nombre en **Revisar** porque no coincide con otro documento del lote.

[[IMG es-u-direccion.png|Datos para el EOIR-33/IC y el AR-11 con su fuente, estado y botón «Copiar» (datos ficticios).]]

**Paquete de presentación.** Desde la v18.26, CaseReady ya no arma el paquete de presentación en Word, porque no incluía el contenido del escrito ni los datos del lote. La portada, el índice de pruebas, las pestañas y los certificados se preparan en Word aparte. La revisión sigue indicando qué falta (portada, número A en cada página, certificado de notificación, traducciones) y el **Word con cambios controlados** sigue disponible.

*Ejemplo (datos ficticios).* Tras revisar la moción para consignar pruebas de Ana Ejemplo Prueba, la tabla marca en **Falta** el certificado de notificación; se añade en el Word del propio escrito, con el texto sugerido de esa fila.

**Reglas nuevas desde esta revisión** (desde la v18.14). Si abres una revisión guardada antes de un cambio de reglas que le afecta, aparece arriba un recuadro con la fecha de la revisión y la lista de cambios que le tocan (por ejemplo, la fila de la posición del DHS no sale en una moción ante la BIA). **Revisar otra vez** repite la revisión con el mismo escrito y las mismas opciones (tipo, fecha, representación y cotejo de datos); la anterior se conserva en **Revisiones guardadas**. En línea, el escrito tiene que estar en el lote de documentos. El cotejo de formularios tiene el mismo aviso con **Cotejar otra vez**.

[[IMG es-u-reglas-nuevas.png|Aviso de reglas nuevas en una revisión guardada de prueba, con el botón «Revisar otra vez».]]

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

La **fecha de nacimiento** y la **nacionalidad** no son requisito del escrito: la portada pide nombre completo, número A, tipo de procedimiento y audiencia (EOIR Policy Manual, Parte II, cap. 2.3(c)(6)). Si la moción no las trae, quedan **No consta** con la nota «No es obligatorio en la moción», aunque estén en los documentos; si la moción las escribe, se cotejan como los demás datos (desde la v18.13). *Ejemplo (datos ficticios):* la moción de cambio de sede de Ana Ejemplo Prueba solo da su nombre y su número A, y su EOIR-33 trae la fecha de nacimiento: la fila queda «No consta», no ámbar.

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

**Anexos dentro del mismo PDF.** Si el escrito trae sus anexos en el mismo archivo, CaseReady separa el escrito, la orden propuesta y cada anexo (por su portada «EXHIBIT A», «Tab 3» o «Anexo B») y los lista en **Documentos dentro del archivo**; cada parte se coteja como un documento distinto. Las páginas escaneadas se leen con OCR.

- **Tasa pagada:** el recibo de pago de EOIR («Payment Receipt», con su «Payment Tracking ID») o el EOIR-26A cuenta como «Tasa pagada o solicitud de exención».
- **EOIR-33:** la dirección actual del escrito se coteja con la dirección nueva del formulario y la dirección anterior («address of record with the Court was…») con la anterior. Funciona con el formulario en español y con escaneos a dos columnas. Una portada que solo describe el EOIR-33 no sustituye al formulario.
- **Dirección escrita en una frase libre:** si el escrito no presenta la dirección con un rótulo («Address:», «resides at», «Ahora vivo en»…), CaseReady busca en su texto la dirección de cada anexo: el mismo número de casa, el nombre de la calle cerca y el mismo código postal si el anexo lo trae. Si la encuentra, la coteja y dice de qué anexo salió («Dirección encontrada en el texto del escrito a partir de la de…»). El mismo número con otra calle u otro código postal no cuenta.
- El ZIP se compara con o sin los 4 dígitos finales (65536 = 65536-3720 = 655363720).

[[IMG es-u-tasa.png|Recibo de pago de EOIR en el Exhibit A: la tasa queda «Presente» (datos ficticios).]]

[[IMG es-u-anexos.png|Cotejo de una moción para reabrir con sus anexos: dirección actual y anterior confirmadas con el EOIR-33 escaneado del Exhibit B (datos ficticios).]]

Las revisiones guardadas antes del 25 de diciembre de 2026 conservan su resultado; vuelve a revisar la moción para ver los anexos con estas reglas.

**Revisar datos dudosos con IA (opcional).** Si hay datos que no coinciden o faltan, aparece **Revisar datos dudosos con IA**. En el portal en línea usa Claude y pide marcar la autorización para enviar el texto del escrito y de los documentos. En CaseReady Local hay dos botones: **con Claude (recomendado)**, que pide marcar antes **Autorizo enviar el texto de estos documentos a Anthropic Claude**, y **con Ollama**, con el que el texto no sale de la Mac. Solo se acepta un valor si aparece literalmente en la cita de la página indicada; el resto se descarta.

**Novedades: el vigilante diario (listener)**

CaseReady revisa cada mañana ocho fuentes oficiales y cruza lo nuevo con los casos de la firma. El resultado aparece en la pestaña **Novedades**. No hace falta hacer nada para que funcione: basta con que cada escrito tenga su revisión de citas guardada.

| Fuente | Qué trae | Cuándo |
| --- | --- | --- |
| BIA y AG (índice de precedentes de EOIR, justice.gov/eoir) | Precedentes nuevos, con su encabezado (headnote) y los precedentes que revocan o modifican | Cada día |
| Tribunales federales de apelación (GovInfo) | Decisiones de los circuitos en casos de inmigración y los precedentes que citan, siguen o rechazan | Cada día |
| Federal Register | Reglas y avisos nuevos sobre el título 8 del C.F.R., con su fecha de entrada en vigor y el plazo de comentarios | Cada día |
| USCIS (uscis.gov) | Alertas y cambios de formularios (por ejemplo, una edición nueva del I-589), con los formularios afectados | Cada día |
| EOIR (memorandos de política) | Memorandos de política nuevos (PM) del Policy Manual de EOIR | Cada día |
| Corte Suprema (supremecourt.gov) | Opiniones del término actual y del anterior sobre inmigración, con los precedentes que citan | Cada día |
| EOIR · Policy Manual (tabla de cambios, apéndice O) | Cambios del manual de práctica de las cortes; los de la Parte II (o de todo el manual) llegan como aviso a los casos de mociones | Cada día |
| Federal Register · TPS | Avisos de designación, extensión o terminación de TPS (de USCIS), que se cruzan con los casos que tienen el formulario I-821 | Cada día |

El boletín de visas del Departamento de Estado no está incluido: su sitio no permite la consulta automática desde el servidor. Revísalo en travel.state.gov.

La revisión corre cada día a las 11:40 UTC (6:40 a. m. hora del Este en invierno; 7:40 a. m. con el horario de verano). Arriba de la pestaña se ve la hora de la última revisión de las fuentes y cuántos casos tienen revisión de citas.

**Qué vigila de cada caso.** CaseReady usa la revisión de citas más reciente de cada escrito y guarda solo su perfil, nunca el texto: los precedentes que cita, la corte de inmigración y su circuito (por ejemplo, San Antonio y Dallas → 5.º Circuito; Chicago → 7.º; Miami → 11.º), los temas del escrito y si la persona comparece pro se. El tema principal sale del tipo de moción (cambio de sede, reabrir o reconsiderar, orden en ausencia, aplazamiento; asilo para el pago de la tarifa; credibilidad y prueba para consignar pruebas); los demás, del texto (por ejemplo, el asilo que se pide como alivio).

La corte se lee del escrito (la ciudad, «X IMMIGRATION COURT», «AT X» o la dirección con su código postal). Si un caso aparece con **circuito sin identificar**, elige el estado de su corte en **Estado de la corte**: desde ese momento recibe las decisiones de su tribunal de apelación.

Los casos con cotejos de formularios aparecen como «Formularios USCIS: I-589, I-765» y se vigilan por esos formularios, sin circuito. Cada caso tiene el botón **Dejar de vigilar**: úsalo con los casos de prueba o ya presentados, que dejan de generar avisos. Aparecen abajo en **Casos sin vigilar**, con **Volver a vigilar**.

[[IMG es-u-news-casos-v2.png|Casos que vigila: dos mociones, un caso con cotejos de I-589 e I-765, el botón «Dejar de vigilar» y un caso de prueba en «Casos sin vigilar» (casos ficticios).]]

**Niveles de aviso.**

| Nivel | Cuándo aparece |
| --- | --- |
| Revisar ya | Un circuito rechaza o cuestiona un precedente que cita el caso, o la BIA o el AG lo revocan o modifican |
| Revisar | Una decisión del circuito del caso cita uno de sus precedentes, o un precedente nuevo de la BIA trata el tema principal de la moción |
| Revisar (regla) | Una regla del Federal Register sobre un tema del caso entra en vigor en los próximos 60 días; la última semana llega un **recordatorio** como aviso nuevo («Recordatorio: entra en vigor el…») |
| Revisar (formulario) | USCIS publica una alerta o un cambio de un formulario que el caso tiene en el cotejo, o el Federal Register publica un aviso de TPS y el caso tiene el I-821 |
| Para tu información | Una decisión del mismo circuito sobre un tema del caso, un precedente sobre un tema secundario, una regla nueva sobre el tema, una alerta de USCIS o memorando de EOIR sobre un tema del caso, o un cambio de la Parte II del Policy Manual de EOIR (casos de mociones) |

Para no llenar la pestaña de avisos, CaseReady muestra como máximo 5 avisos «Para tu información» por caso, solo cuenta como tema de un circuito el tema principal de la decisión y descarta las decisiones de un circuito que no es el del caso cuando solo coinciden en un tema secundario.

**Cómo leer un aviso.** Cada novedad muestra la fuente y la fecha (en las reglas, también **En vigor** y **Comentarios hasta**), el nombre de la decisión con **Abrir la fuente**, su encabezado, los temas (y los formularios, en las de USCIS) y, debajo, un aviso por cada caso afectado: el nivel, el caso (pulsa para abrirlo en **Mociones y citas**) y el motivo («Mismo tema del caso…», «Cita un precedente del caso…», «Entra en vigor el…»).

- **Qué hacer:** en los avisos «Revisar ya» y «Revisar», una línea dice en una frase qué conviene hacer (por ejemplo, «Comprueba si la regla afecta al escrito antes de presentarlo»).
- **Útil / No aplica / Ya lo sabía:** marca cada aviso con un toque. La respuesta queda guardada para la firma y no cambia el caso.
- **Ajuste automático:** cuando la firma marca **No aplica** en 3 avisos del mismo tipo de fuente y el mismo motivo (por ejemplo, tres precedentes de la BIA que solo coinciden por el tema), los avisos de ese grupo bajan a **Para tu información**, llevan la marca «Bajado por sus respuestas» y dejan de ir en el resumen por correo. No desaparecen de la pestaña. Los avisos **Revisar ya** nunca bajan, y **Útil** y **Ya lo sabía** no cuentan. El recuadro **Avisos bajados por sus respuestas** muestra cada grupo; **Restablecer** devuelve sus avisos al nivel normal y la cuenta empieza de nuevo. El ajuste es de cada firma.

[[IMG es-u-news-ajuste.png|Recuadro «Avisos bajados por sus respuestas» con un grupo y el botón Restablecer (datos ficticios).]]

[[IMG es-u-news-v2.png|Pestaña Novedades con una regla del Federal Register que entra en vigor, un precedente de la BIA, una alerta de USCIS y un memorando de EOIR, con «Qué hacer» y los botones Útil / No aplica / Ya lo sabía (casos ficticios).]]

[[IMG es-u-news-aviso.png|Resumen y primer aviso de la prueba del 24/12/2026: un precedente nuevo de la BIA sobre mociones para reabrir, marcado «Revisar» para el Caso 1.]]

**Qué hacer con cada nivel.**

- **Revisar ya:** lee la decisión antes de presentar. Si el precedente que cita el escrito fue revocado, modificado o rechazado en su circuito, corrige o justifica la cita.
- **Revisar:** lee la decisión y decide si conviene citarla o distinguirla en el escrito.
- **Para tu información:** no exige cambios; sirve para estar al día del circuito y del tema.

**Prueba con casos reales (24/12/2026).** Con cuatro escritos reales de prueba cargados, con los nombres sustituidos (una moción para reabrir una orden en ausencia en San Antonio y tres de cambio de sede en Chicago, Miami y Dallas), el vigilante encontró 4 novedades y 5 avisos, ninguno de «Revisar ya»: dos precedentes nuevos de la BIA sobre mociones para reabrir (Revisar, Caso 1), una decisión del 5.º Circuito sobre órdenes en ausencia (Para tu información, Casos 1 y 4) y una del 7.º Circuito sobre asilo (Para tu información, Caso 2).

- El filtro **Mostrar** elige entre las novedades que afectan a tus casos, todas, o solo BIA / AG, tribunales de apelación, Corte Suprema, Federal Register, USCIS, EOIR · memorandos o EOIR · Policy Manual. Una opinión de la Corte Suprema que cita un precedente del caso se marca **Revisar**.
- Una revisión guardada antes del 24 de diciembre de 2026 no tiene la corte ni los temas: vuelve a revisar el escrito para que el caso quede vigilado por circuito y tema.
- Las novedades no cambian ninguna revisión guardada ni valoran el fondo: indican qué conviene leer antes de presentar.

Cada administrador ve en el panel cuántos avisos nuevos tiene y puede recibirlos por correo en un resumen diario: ver **Avisos para los administradores** en el capítulo 7.

En el portal en línea, la pestaña la usa el administrador y solo cruza los casos de su firma. CaseReady Local tiene su propia pestaña **Novedades** en la barra lateral (capítulo 8): cruza las mismas fuentes con las revisiones y cotejos guardados en la Mac, sin enviar los casos al servidor.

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

En el portal en línea, exportar e importar es solo para el propietario. Las señales nunca se exportan en el archivo.

**Sincronización automática con CaseReady Local:** en el portal, **Configuración › Lecciones › Sincronización con CaseReady Local** genera un **Código de conexión**. En la Mac, pégalo en **Configuración › Lecciones › Sincronización con el servidor**. Desde ahí, CaseReady Local envía solo, tras cada corroboración o aprobación (y cada 30 minutos), sus señales ya anonimizadas y sus lecciones aprobadas o retiradas, y recibe las del servidor. Nunca envía documentos, expedientes ni textos de clientes. Cada Mac usa su propio código (hasta 3 conectadas; la cuarta desconecta la más antigua), y **Sincronizar ahora** fuerza un envío.

**Lecciones propuestas por CaseReady:** cuando el equipo corrige lo mismo varias veces, CaseReady propone la lección. También refuerza las alertas que aciertan: si un requisito de una moción resultó faltar de verdad en 2 o más escritos (40 % o más de las veces), propone «no lo descartes sin la cita literal del escrito». Las propuestas solo se aplican cuando se aprueban.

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

Para cada punto elige el **Estado de corroboración** (Pendiente, Corroborado contra fuente, Discrepancia encontrada o No se pudo corroborar), el **Tipo de fuente**, escribe el documento, la página, la referencia o la URL, y qué se cotejó con su resultado y limitaciones. Marca la confirmación y pulsa **Guardar corroboración**. Cada punto se colorea según el estado guardado: verde si está corroborado, rojo si hay una discrepancia y gris si no se pudo corroborar; la caja **Corroboraciones completadas** los lista con un enlace a cada uno. La declaración del cliente no cuenta como corroboración independiente. Corroborar no aprueba el informe ni habilita la entrega. Si vuelves a revisar la misma moción, se muestran los puntos de la revisión nueva.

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

Cada expediente avanza por 7 fases, numeradas del 1 al 7 en todas las pantallas; una fase completada conserva su número con una marca ✓. El cliente, el preparador y el abogado asignados reciben un correo cada vez que el expediente avanza. Los administradores de la firma reciben los avances en un resumen diario o en el momento, según elijan (ver **Avisos para los administradores**, más abajo). Los correos salen desde info@preparadordeformularios.com, solo enlazan al portal y nunca llevan documentos ni el informe.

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

[[IMG es-u-fases-numeros.png|Fases numeradas: tres completadas (con ✓), la cuarta en curso y las demás pendientes (datos de prueba).]]

[[IMG fases-admin.png|Panel de fases del administrador (datos de prueba).]]

[[IMG correo-cliente.png|Correo al cliente cuando se entrega el informe final.]]

**Avisos para los administradores**

Además de los correos al cliente y al equipo asignado, cada administrador de la firma (dueño o administrador) recibe avisos de lo que pasa en sus expedientes y de lo que encuentra el vigilante de Novedades. La plataforma funciona igual: es una firma más.

[[IMG es-u-avisos-diagrama.png|Cómo llegan los avisos al administrador.]]

**En el panel.** Cuando el vigilante encuentra algo para los casos de la firma, la pestaña **Novedades** muestra cuántos avisos nuevos hay (en naranja si alguno es «Revisar ya») y arriba aparece un recuadro con los tres más importantes y **Ver novedades**. Al abrir la pestaña, los avisos nuevos llevan la etiqueta **Nuevo** y quedan vistos solo para ti: los demás administradores siguen viéndolos como nuevos hasta que entren.

[[IMG es-u-aviso-panel.png|Aviso en el panel con 5 avisos nuevos e insignia en la pestaña Novedades (nombres de casos sustituidos).]]

[[IMG es-u-news-nuevo.png|Avisos nuevos marcados «Nuevo» en la pestaña Novedades.]]

**Por correo.** Cada administrador elige en **Novedades › Avisos por correo para ti**:

| Opción | Avance de las fases | Novedades para tus casos |
| --- | --- | --- |
| Resumen diario (valor inicial) | Las fases que avanzaron en las últimas 24 horas, en un solo correo a las 13:00 UTC (8:00 a. m. hora del Este en invierno; 9:00 a. m. en verano) | Los avisos nuevos que no recibiste antes, en el mismo correo |
| Un correo por cada avance | Un correo en el momento en que un expediente avanza de fase | — |
| Resumen diario y aviso inmediato de «Revisar ya» (solo Novedades) | — | El resumen diario y, además, un correo en el momento en que aparece un aviso «Revisar ya», con su línea «Qué hacer» |
| Sin correo | No recibes correos de fases | No recibes correos de Novedades (los sigues viendo en el panel) |

En **Idioma de los correos** eliges si te llegan en español o en inglés.

[[IMG es-u-avisos-correo-v2.png|Preferencias de correo de cada administrador, con el aviso inmediato de «Revisar ya».]]

- El resumen diario sale si hubo avances, avisos nuevos o plazos en los próximos 7 días (desde la v18.15, sección «Plazos de los próximos 7 días»); un aviso ya enviado no se repite, pero un plazo se recuerda cada día hasta su fecha.
- Los correos no llevan documentos ni texto de los escritos: solo el código del expediente, su título, la fase o el nombre de la decisión.
- Los preparadores y abogados no reciben estos avisos: siguen recibiendo los correos de fase de los expedientes que tienen asignados.
- En el horario de verano el resumen llega una hora más tarde (9:00 a. m., hora del Este).

**El correo de Novedades.** El resumen diario llega con el asunto «CaseReady · Resumen diario · Nombre de la firma» (si hay avisos urgentes, añade «1 para revisar ya»). Trae dos bloques: **Avances de fase** (código del expediente, título y fase alcanzada) y **Novedades para tus casos**, ordenadas de más a menos urgente (nivel, caso y nombre de la decisión o regla), y el botón **Abrir CaseReady**. No incluye documentos ni texto de los escritos.

Cada aviso de Novedades llega como una tarjeta, con el mismo formato de la pestaña: la fuente con su color, el nivel, la fecha, el título con enlace, **Afecta a:** con el nombre del caso, los temas, un resumen breve y **Qué hacer**. El aviso inmediato «Revisar ya» usa las mismas tarjetas.

[[IMG es-correo-novedades.png|Ejemplo del resumen diario: avances de fase y avisos de Novedades en tarjetas (firma, casos y novedades ficticios).]]

[[IMG es-u-correo-fase.png|Ejemplo de correo por avance de fase (firma y caso ficticios).]]

**Ejemplos.**

- *La dueña quiere enterarse de todo sin llenarse de correos:* deja **Resumen diario** en las dos opciones. Cada mañana recibe un correo con los expedientes que avanzaron y los avisos nuevos de Novedades; los días sin nada no recibe correo.
- *El administrador que reparte el trabajo quiere saber al momento cuándo un caso pasa al abogado:* elige **Un correo por cada avance** en fases y **Sin correo** en Novedades; las novedades las ve en el panel.
- *Un aviso «Revisar ya»:* aparece en naranja en la insignia, encabeza el recuadro del panel y el asunto del resumen dice «1 para revisar ya». Abre **Novedades**, lee la decisión con **Abrir la fuente** y revisa el escrito del caso antes de presentar.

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
| Analizar con IA · Claude (recomendado) | Claude Sonnet 5.6 (o Gemini o ChatGPT, el proveedor activo) | El texto seleccionado, no el PDF | Uso normal: es el motor más fiable para cotejar identidades y datos |
| Analizar con Ollama | Ollama (qwen3:4b-instruct) | Nada | Firmas o expedientes en los que nada puede salir de la Mac |

Si Claude está configurado, su botón es el principal. La **revisión de datos dudosos** de una moción y la **revisión previa con IA** ofrecen los mismos dos motores: **con Claude (recomendado)**, tras marcar la autorización de envío, o **con Ollama**. Cada revisión con Claude reserva su costo máximo dentro del límite local de US$20 al mes; si no alcanza, no se llama a Claude.

[[IMG es-local-ia-botones.png|Revisión de datos dudosos en CaseReady Local: Claude (recomendado) con su casilla de autorización, u Ollama (datos ficticios).]]

¿Por qué Claude? En el laboratorio de casos ficticios, los modelos pequeños confundieron a qué persona pertenecía un documento; Sonnet 5.6 no. Ollama sigue siendo útil cuando la privacidad total pesa más que la precisión, pero su revisión es orientativa: el motor de reglas y tu cotejo son los que mandan.

Antes de enviar a una IA externa aparece una confirmación con la empresa, el modelo, los documentos, las páginas y las llamadas. Puedes **Cancelar** un análisis en curso.

**Configuración IA**

1. Abre **Configuración** y elige la subpestaña **Configuración IA**. Hay una tarjeta para Claude (Anthropic), Gemini (Google) y ChatGPT (OpenAI).
2. Escribe tú la clave de API del proveedor y, si quieres, cambia el modelo.
3. Marca la aceptación de la política de datos de esa empresa y pulsa **Guardar**. La aceptación es por proveedor.
4. Pulsa **Usar … en el botón IA** para elegir el proveedor activo. **Quitar clave** borra la clave.

[[IMG config-ia.png|Configuración IA en CaseReady Local (claves de prueba, nunca se muestran).]]

Las claves se guardan en un archivo que solo tu usuario de la Mac puede leer y nunca se envían a la página.

**Papelera del expediente:** en Local, **Eliminar documento** (o **Eliminar D3 (copia)** desde Duplicados) pide una segunda confirmación y mueve el documento a la papelera, al final de **Documentos**. **Recuperar** lo devuelve con su aprobación u observación.

**Lecciones en Local:** la subpestaña **Configuración › Lecciones** funciona como en el capítulo 6. Con el código de conexión, Local sincroniza solo sus señales anonimizadas y sus lecciones con el servidor; las lecciones que apruebas en Local se aplican a todas las firmas.

**Interfaz en inglés:** el botón **EN** traduce toda la interfaz de Local, incluidas las alertas y las explicaciones de las citas, y se recuerda al reabrir; **ES** vuelve al español.

**Mociones y citas en Local:** la pestaña **Mociones y citas** revisa los escritos guardados en la Mac (capítulo 5), con las mismas tarjetas de **Tipo de revisión** y el botón **Continuar a corroborar información**. Verifica las citas como el portal (capítulo 5): eCFR, el Título 8 oficial, el índice de EOIR y las señales de los circuitos se descargan a la Mac; los casos federales se consultan al servidor de CaseReady con el código de conexión y solo envían la cita. El texto no sale de la Mac. Las novedades se ven en el portal en línea. El cotejo de datos usa los documentos guardados en la Mac y, si lo pides, Ollama. **Corroborar información** muestra también los puntos de la revisión de moción más reciente.

**Páginas en blanco en Local:** con el lector de PDF actualizado, una página sin texto queda marcada «sin texto legible» y no detiene la lectura. La lectura de manuscritos con IA es solo del portal en línea.

**Fases del expediente en Local**

La pestaña **Fases** muestra las mismas 7 fases del portal en línea, y cada tarjeta de **Expedientes** las resume con su número y «Fase X de 7». Desde la versión 2026.12.26.1, las fases completadas conservan su número con una marca ✓ (antes solo se veía la marca).

1. **Documentos recibidos**, **Documentos aprobados** y **Análisis documental** se marcan solas con lo que ya hay en la Mac. Las demás las marcas con **Marcar**; al marcar una fase, las anteriores quedan completas.
2. **Desmarcar** quita esa fase y las siguientes que marcaste a mano.
3. **Avisar a la firma** abre un borrador de correo para la firma (el correo de la firma es obligatorio al crear el expediente) en tu app de correo, con la fase alcanzada y la lista de fases, en el idioma elegido con ES / EN. CaseReady Local no envía nada: tú revisas y envías el correo.

[[IMG local-fases.png|Pestaña Fases en CaseReady Local (datos de prueba).]]

**Plazos del expediente** (desde la v18.15). En **Revisión y entrega**, debajo de las fases, el panel **Plazos del expediente** junta las fechas que CaseReady leyó en las revisiones guardadas y los plazos que añade la firma:

| Fecha | De dónde sale |
| --- | --- |
| Plazo de la moción | El vencimiento calculado (por ejemplo, 90 días para reabrir desde la orden final) |
| Audiencia | La fecha de la audiencia leída en el escrito |
| Presentar pruebas | En una moción para consignar pruebas, el último día para que la corte las reciba: 30 días antes de la audiencia individual o 15 antes de la master (EOIR Policy Manual, Parte II, cap. 2.1(b)) |
| Añadido por la firma | Un plazo con título, fecha y nota opcional; **Quitar** lo borra |

Cada fecha sale **Vencido**, **Urgente** (7 días o menos) o **Próximo**; los vencidos se ocultan salvo que marques **Mostrar los vencidos**. **Descargar calendario (.ics)** lleva todas las fechas a Google Calendar, Outlook o el Calendario de Mac, con un aviso 7 días antes. Los administradores reciben los plazos de los próximos 7 días de todos los casos en el **resumen diario** por correo. Son plazos orientativos: los confirma el abogado.

*Ejemplo (datos ficticios).* Tras revisar la moción de pruebas de Ana Ejemplo Prueba (audiencia individual el 15 de enero de 2027), el panel muestra la audiencia y, con la fecha añadida a mano «Enviar el EOIR-33 a la corte» (2 de enero), un plazo urgente.

[[IMG es-u-plazos.png|Plazos del expediente de prueba: un plazo añadido a mano (urgente) y la audiencia individual leída en el escrito (próxima).]]

En CaseReady Local, el mismo panel **Plazos del expediente** está debajo de las fases. Local no envía correos: descarga el calendario para recibir el aviso 7 días antes.

**Novedades en Local**

Desde la versión 2026.12.26.4, CaseReady Local tiene la pestaña **Novedades** en la barra lateral, con las mismas ocho fuentes y los mismos niveles del capítulo 5.

1. Local descarga del servidor de CaseReady la lista pública de novedades (solo fuentes oficiales, sin datos de ninguna firma) al abrir la pestaña y, como máximo, cada 6 horas. **Actualizar ahora** la descarga de nuevo.
2. El cruce con los casos se hace en la Mac, con las revisiones de **Mociones y citas** y los cotejos de formulario guardados allí. **Ningún dato de los casos sale de la Mac.**
3. Cada aviso muestra el nivel, el caso, el motivo, **Qué hacer** y los botones **Útil / No aplica / Ya lo sabía**. En **Casos que vigila** (caja azul) están **Estado de la corte** y **Dejar de vigilar**; los casos dejados de vigilar aparecen en **Casos sin vigilar** con **Volver a vigilar**. El ajuste automático por las respuestas **No aplica** funciona igual que en el portal (desde la versión 2026.12.27.1).
4. **Todas las novedades recientes** lista las 40 más recientes en tarjetas: fuente con su color, fecha, título con enlace, temas y un resumen breve; las que afectan a un caso dicen a cuál («Afecta a: …»).
5. Sin conexión, la pestaña muestra la última lista guardada y lo indica («Sin conexión: se muestra la última copia guardada»).

Local no envía correos de novedades: revisa la pestaña al empezar el día.

[[IMG es-local-news.png|Pestaña Novedades en CaseReady Local: un aviso de TPS para un caso con cotejo del I-821, la caja Casos que vigila y la lista de novedades recientes (datos ficticios).]]

## 9. Configuración, administración y solución de problemas

**Métricas del piloto** (desde la v18.18). La pestaña **Métricas del piloto** resume, para el periodo que elijas (7, 30, 90 o 365 días):

| Métrica | Qué cuenta |
| --- | --- |
| Escritos y revisiones | Escritos revisados, revisiones de mociones y porcentaje de citas verificadas |
| Reglas que más marcan | Cada requisito marcado «Falta» o «Revisar», en cuántos escritos, y cuántas veces una revisión posterior del mismo escrito ya lo encuentra («corregido después») |
| Textos insertados en Word | Los textos sugeridos que se insertaron con **Word con cambios controlados** (desde la v18.18) |
| Novedades | Respuestas Útil / No aplica / Ya lo sabía |
| Avisos de Corroborar | Confirmados frente a falsas alarmas |

Cada firma ve solo sus datos; la plataforma ve todas o elige una. Solo cuenta reglas y estados: nunca texto de los escritos ni datos de clientes. Un requisito que se marca mucho y casi nunca se corrige puede ser una regla demasiado estricta.

En CaseReady Local, **Informes** tiene **Métricas de este Mac** con las mismas cifras de las revisiones guardadas en la Mac.

[[IMG es-u-metricas.png|Métricas de este Mac en CaseReady Local con datos de prueba: reglas que más marcan y corrección posterior.]]


**Reglas de presentación de formularios**

1. En **Cotejo de formulario**, busca la tabla **Reglas de presentación de formularios**.
2. Pulsa **Editar** en el formulario. Escribe las ediciones aceptadas (MM/DD/AA, separadas por comas), la tasa vigente y la página oficial de origen (uscis.gov, federalregister.gov o justice.gov).
3. Pulsa **Guardar y marcar como verificadas hoy**. Las reglas se marcan como desactualizadas a los 30 días: vuelve a verificarlas en uscis.gov.

**Configuración (portal en línea)**

El módulo **Configuración** agrupa dos subpestañas:

- **Configuración IA:** muestra, solo para consulta, si el análisis con IA está activado, el proveedor (Claude), el modelo general y el de análisis y si se permiten documentos reales. La clave y el modelo se cambian en la configuración privada del servidor, nunca desde el navegador.
- **Lecciones:** las lecciones de la firma (capítulo 6).

[[IMG es-u-config-ia.png|Configuración del portal en línea: subpestaña Configuración IA, solo lectura, con el modelo general y el de análisis (datos de prueba).]]

**Qué modelo usa cada tarea (portal en línea)**

| Tarea | Modelo |
| --- | --- |
| Cotejo de formularios contra documentos de identidad, revisión previa con IA, revisión de datos dudosos de mociones y análisis del expediente | Claude Sonnet 5.6 |
| Transcripción de documentos manuscritos (lee cada página, no compara personas) | Claude Haiku 5.5 |

El cotejo de mociones, la verificación de citas y las reglas de USCIS no usan IA. Todas las llamadas a Claude necesitan la autorización correspondiente y cuentan en el presupuesto mensual de IA.


**Administración general (portal en línea)**

- **Revisores:** da o quita acceso por correo y asigna expedientes.
- **Presupuesto de IA:** el servidor limita el gasto mensual de IA y reserva el costo máximo antes de cada llamada. Si el plan supera el presupuesto, no se envía nada.
- **Seguridad:** solo cuentas de Google autorizadas; el cliente no ve el cotejo ni las notas internas; cada acción queda en la auditoría; la base se respalda antes de cada actualización del servidor, cada día (copia verificada de las bases) y con una instantánea diaria del disco.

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
| Franja amarilla «Tu sesión expiró. Recarga la página…» | Venció el inicio de sesión de Google | Pulsa **Recargar** y vuelve a entrar; no se perdió ningún dato |
| Franja «Sin conexión a internet…» | La computadora perdió la conexión | Revisa la conexión; la franja se quita sola al volver |
| **Cambiar expediente** no parece hacer nada | Versión anterior a la v17.95 guardada en el navegador | Recarga con Cmd+Shift+R (Ctrl+Shift+R en Windows) |
| Un caso de prueba o ya presentado sigue dando avisos | Se sigue vigilando | Pulsa **Dejar de vigilar** en **Novedades › Casos que vigila** |
| «La revisión con IA no está disponible por ahora…» | La firma llegó al uso de IA del mes | Las funciones sin IA siguen funcionando; avisa a Forms Preparer |
| Un caso de Novedades dice «circuito sin identificar» | El escrito no dice la ciudad de la corte | Elige el estado en **Estado de la corte**, en **Casos que vigila** |
| «El servidor se está actualizando o no respondió…» | Se instalaba una versión nueva del portal | Espera unos segundos y repite la acción; no se perdió ningún dato |
| Una página dice «sin texto legible» | Es una página en blanco, de firmas o una imagen sin texto | Revisa esa página en el original; si es manuscrita, vuelve a cargar el documento con **Documento manuscrito** |
| La lectura de un manuscrito tarda | Claude transcribe página por página | Espera con la página abierta; cada página cuenta en el presupuesto de IA |
| El análisis con Ollama parece detenido | Expediente grande para la memoria de la Mac | **Cancelar** y usar **Analizar con IA** |
| «La cuenta de Anthropic no tiene crédito» | Se acabó el saldo de la API de Anthropic | Recárgalo en platform.claude.com › **Settings › Billing** (también desde el navegador del móvil) y activa la recarga automática |
| El botón IA está gris | Ningún proveedor tiene clave y aceptación | Configúralo en **Configuración › Configuración IA** |
| Un archivo .command no abre | macOS bloquea archivos descargados | **Configuración del Sistema › Privacidad y seguridad › Abrir de todos modos** |
| No se lee el número A de un PDF | El PDF es una imagen escaneada | Revisa el texto OCR y escribe el valor a mano |
| Una cita sale «Sin verificar» | La fuente no respondió en ese momento, o el tomo federal es muy reciente | Repite la revisión más tarde; las demás citas no se ven afectadas |
| Un caso no aparece en «Casos que vigila» | No tiene revisión de citas, o se guardó antes del 24/12/2026 | Revisa el escrito en **Mociones y citas** |
| La moción pro se pide la firma del abogado | El escrito no dice «pro se» | Marca **Pro se (sin abogado)** en **Representación** y vuelve a revisar |
| Una lección no se aplica | Sigue Propuesta o está retirada | Apruébala; revisa la lista de Aprobadas |
| Importar dice «no es una exportación de lecciones» | El archivo no es una exportación de lecciones o se modificó | Vuelve a exportar desde la otra edición e importa ese archivo sin cambios |
| El plazo de la moción no aparece | Falta la fecha de la decisión | Escribe la fecha y vuelve a pulsar **Revisar** |
