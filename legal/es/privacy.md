<!-- v:2026-12-13b -->

# Política de privacidad

Esta herramienta es una página puramente front-end. No hay cuentas ni registro, y no se recogen números de teléfono, correos, documentos de identidad ni datos personales. Todas las funciones se ejecutan en el navegador. El sitio no tiene servidor ni base de datos de usuarios.

A continuación se detalla qué datos quedan en su dispositivo, qué solicitudes salen de él, cómo borrarlos y cómo se tratan el idioma y las copias de seguridad.

## 1. Datos que quedan en su dispositivo

| Categoría | Ubicación | Uso | Cómo borrar |
|---|---|---|---|
| Preferencias | localStorage, claves que empiezan por `tvbox_` | Tema, idioma, valores del reproductor, fuentes activas y resultados de disponibilidad, detección de anuncios y umbral, modelo de voz, estilo de subtítulos, modo de proxy CORS, secciones de modelos plegadas, precarga | Borrar cada elemento en Ajustes o borrar los datos del sitio |
| Aceptación de términos | localStorage, clave `tvbox_legal_agree` | Guarda la versión y fecha aceptadas para no preguntar en cada visita; sin datos de identidad | Borrar los datos del sitio |
| Favoritos e historial | Base local del navegador (IndexedDB) | Página de inicio, reanudar, favoritos, posición de reproducción | Borrar en Ajustes o borrar los datos del sitio |
| Avatar y nombre | Base local del navegador (IndexedDB) | Nombre y avatar en Ver juntos, generados automáticamente por defecto | Cambiar en Ajustes o borrar los datos del sitio |
| Mensajes de Ver juntos | Base local del navegador (IndexedDB) | Conserva el chat visible en este dispositivo | Borrar los datos del sitio |
| Subtítulos y estilo | localStorage | Subtítulos importados y su estilo | Borrar en el reproductor o en Ajustes |
| Archivos de modelo | Caché del navegador (Cache Storage, caché `tvbox-adm` y cachés de reconocimiento de voz) | Modelos de detección de anuncios y de voz, descargados una vez y reutilizados sin conexión | Borrar la caché del modelo en Ajustes o borrar los datos del sitio |
| Archivo de copia | Archivo que usted exporta | Migración a otro dispositivo | Consérvelo o bórrelo usted mismo |

Nada de esto tiene copia en servidor. Al borrar los datos del sitio o desinstalar la aplicación web se eliminan los datos locales; no hay copia en la nube para restaurarlos. Las copias que usted exporte no las guarda esta herramienta.

## 2. Qué contiene una copia

Una copia exportada contiene por defecto todos los ajustes y datos migrables: preferencias, idioma, lista de fuentes e interruptores, resultados de disponibilidad, favoritos, historial de visionado, historial de búsqueda, detección de anuncios y umbral, modelo de voz, estilo y subtítulos importados, ajustes del reproductor, posiciones de reproducción, perfil e interruptores de Ver juntos y la versión de términos aceptada.

Solo se excluyen: la caché de recomendaciones de inicio, los segmentos temporales de descarga y los archivos de pesos de los modelos. La primera se regenera; los otros son grandes y se pueden volver a obtener.

Las copias se cifran con AES-GCM; la clave se deriva de su contraseña de exportación mediante PBKDF2. El archivo se crea solo al pulsar exportar y se guarda donde usted elija. La importación acepta copias de versiones anteriores (backupVersion 1); los campos ausentes toman valores por defecto, de modo que la diferencia de versión no impide importar.

## 3. Solicitudes que salen de su dispositivo

Son la base de la reproducción agregada y la inferencia local, y no pueden completarse dentro de la herramienta.

| Uso | Destinatario | Contenido enviado | Visible para el destinatario |
|---|---|---|---|
| Búsqueda y obtención | Fuentes activas, API añadidas por usted | Palabras clave, paginación | Su IP, identificador del navegador, consulta |
| Retransmisión CORS | Proxies CORS públicos (doubaoapps por defecto, canal de respaldo, se puede desactivar) | URL de destino y parámetros | Su IP, URL de destino, consulta |
| Descubrimiento de títulos Douban | Douban (endpoint rexxar de películas en cartelera), proxy CORS Douban | Solo paginación; el proxy añade automáticamente el Referer del sitio de destino | Tu IP y la dirección solicitada visibles para Douban y el proxy; sin datos de identidad |
| Recursos del reproductor e interfaz | jsDelivr, gcore.jsdelivr, unpkg, cdnjs, Iconify, mdui | Solicitudes de recursos estáticos | Su IP, identificador del navegador, ruta |
| Modelos y documentos legales | GitHub (silverbullet-liang/tvbox-web), jsDelivr, gcore.jsdelivr, ghproxy | Pesos de modelos, índice, documentos legales | Su IP, identificador del navegador, ruta |
| Ver juntos | Brokers MQTT públicos (EMQX, HiveMQ) | ID de sala y mensajes | Su IP, ID de sala, contenido |
| Modelos de reconocimiento de voz | CDN que aloja los archivos | Solicitudes de archivos de modelo | Su IP, identificador del navegador |
| Estado de las fuentes, DNS y certificados | Las ejecuciones de GitHub Actions de este repositorio, Tencent DoH (doh.pub), Alibaba DoH (dns.alidns.com), Cloudflare DoH, Google DoH, las propias fuentes | Nombres de dominio, consultas de registros A, handshakes TLS | Los dominios consultados y la IP del runner de GitHub, no la suya |
| Avisos de riesgo | Este sitio (GitHub Pages) | Solicitud de JSON estático | Su IP, identificador del navegador |
| Búsqueda de subtítulos en línea | OpenSubtitles (rest.opensubtitles.org, dl.opensubtitles.org) | Palabras clave del título, solicitudes de descarga de subtítulos | Su IP, identificador del navegador, el título consultado |
| Búsqueda de subtítulos en línea (Zimuku) | Zimuku (zimuku.org), proxy CORS de Doubao, OCR.Space (API anónima) | Palabras clave del título, solicitudes de descarga de subtítulos; la imagen del CAPTCHA se envía a OCR.Space para reconocerla (si falla, se procesa localmente en el dispositivo, sin subir nada) | Su IP, identificador del navegador, el título consultado; Zimuku y el proxy ven la dirección de la solicitud, OCR.Space ve la imagen del CAPTCHA |

Las comprobaciones de disponibilidad, DNS y certificados de la página de estado se ejecutan de forma programada en los runners de GitHub Actions, no en su navegador, por lo que nunca exponen su IP a esos resolutores ni a las fuentes. El reproductor solo solicita archivos estáticos de este sitio para leer los resultados.

Las fuentes cuyo certificado ha caducado o no es válido, que no permiten establecer HTTPS o que no admiten HTTPS se marcan como de alto riesgo y se desactivan de forma predeterminada. La razón es sencilla: las solicitudes a esas fuentes viajan en texto plano o sin verificación de identidad, por lo que las redes Wi-Fi públicas, los enlaces del operador y los puntos de acceso maliciosos pueden leer o incluso alterar sus términos de búsqueda y solicitudes. Es también una medida concreta de privacidad: mientras una fuente es de alto riesgo, no se contacta con ella en su nombre. Cuando los resultados vuelvan a la normalidad se reactivará automáticamente; aún puede activarla manualmente en Ajustes, bajo su criterio.

El ID de sala de Ver juntos está en el enlace compartido; cualquiera con el enlace puede entrar y los mensajes son técnicamente visibles para el operador del broker. No comparta el enlace públicamente si no quiere que desconocidos lean.

## 4. Lo que nunca se envía

Las imágenes y el audio en reproducción, sus archivos multimedia locales y sus copias nunca salen del dispositivo.

La detección de anuncios y el reconocimiento de voz se ejecutan localmente: se extraen fotogramas y características de audio, el modelo infiere en el navegador y no se envía ningún fotograma ni fragmento de audio. Los resultados se guardan solo en el almacenamiento local.

Sin analítica de terceros, sin SDK de publicidad, sin seguimiento entre sitios, sin cookies de identificación.

## 5. Permisos

| Capacidad | Cuándo se solicita | Uso | Efecto si se rechaza |
|---|---|---|---|
| Notificaciones | Al activar recordatorios | Avisos de actualización y mensajes | Solo no hay avisos; la reproducción no se ve afectada |
| Portapapeles | Al pulsar pegar | Leer un enlace compartido o contraseña de copia | Entrada manual |
| Micrófono, cámara | Al usar la función | Solo para el reconocimiento elegido | Función no disponible |
| Pantalla completa, imagen en imagen, mantener pantalla | Al tocar el reproductor | Capacidades estándar del navegador | Modo de visualización no disponible |
| Acceso a archivos locales | Al elegir un archivo | Leer la copia, subtítulos o medio elegidos | Importación no disponible |

Los permisos nunca se piden en segundo plano y el portapapeles, el micrófono o los archivos nunca se leen sin su acción.

## 6. Conservación

Los datos locales permanecen hasta que los borre o borre los datos del sitio. Las cachés de modelos permanecen hasta borrarlas en Ajustes o hasta que el navegador borre los datos del sitio.

Los datos recibidos por terceros siguen sus propias políticas; esta herramienta no los controla ni guarda copia. Los mensajes de Ver juntos pasan por un broker público y su conservación depende del broker: no envíe contenido que no quiera ver registrado.

## 7. Sus derechos

Puede consultar, modificar o borrar los datos locales en cualquier momento: preferencias y términos mediante los datos del sitio, y favoritos, historial, avatar, nombre, subtítulos y cachés de modelos en Ajustes. También puede exportar una copia e importarla en otro dispositivo.

Si no acepta esta política, deje de usar la herramienta y borre los datos del sitio. Al cambiar la versión de los términos se le pedirá confirmación de nuevo; si no acepta, no se seguirá usando.

## 8. Menores

Esta herramienta no está dirigida a menores de 14 años y no recoge su información. Los tutores deben vigilar lo que los menores envían en salas públicas de Ver juntos.

## 9. Idioma de la interfaz

La interfaz está disponible en ocho idiomas: 简体中文, 繁體中文, English, 日本語, 한국어, Français, Deutsch, Español. En la primera visita se elige según el idioma del navegador y puede cambiarse en Ajustes. La elección se guarda solo en el dispositivo (clave `tvbox_lang`) y nunca se envía.

Los documentos legales están completos en los ocho idiomas; la documentación de los modelos está por ahora en chino simplificado e inglés, y otros idiomas usan el inglés. Cambiar de idioma no altera ajustes ni datos.

## 10. Cambios

Las actualizaciones se publican en esta página con la fecha de versión arriba. Si cambia la versión, al abrir de nuevo se pide reconfirmar los tres documentos; sin aceptación no se sigue usando.

## 11. Contacto

Para preguntas, sugerencias y avisos de derechos, contacte al autor por canales personales. No publique enlaces o fragmentos concretos que infrinjan derechos de autor en comentarios públicos.
