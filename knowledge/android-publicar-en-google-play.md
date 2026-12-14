# Publicar una app Android en Google Play: qué mirar antes de la primera
- Tipo: guía
- Revisada: 2026-12-14
- Estado: a revisar (Google cambia reglas y plazos cada pocas semanas; releer las fuentes antes de cada publicación)
- Relacionadas: `referencia.json`: `app-store-compliance`; `contexto-en-agentes`

## En una línea
Antes de subir una app Android a Google Play hay que tener resuelto: el tipo de cuenta, 14 días de prueba cerrada con 12 testers, una declaración de datos (Data Safety) que coincida con lo que la app hace de verdad, y apuntar a la API de Android exigida. Esta nota rescata del repo `mjmirza/app-store-compliance` lo que sirve para Android; el repo se guarda como referencia y no se instala.

## Qué sabemos (verificado, con fuente)
Contrastado el 2026-12-14 contra las páginas de Google (no contra el repo):
- **Prueba cerrada para cuentas personales** (support.google.com/googleplay/android-developer/answer/14151465): las cuentas personales creadas después del 13 de noviembre de 2023 deben correr una prueba cerrada con **al menos 12 testers** con opt-in continuo durante **14 días** antes de pedir acceso a producción. Quien se sale antes de los 14 días no cuenta. Un comentario del post decía «14 personas»: es un error (son 12 testers y 14 días).
- **API de destino** (developer.android.com/google/play/requirements/target-sdk): desde el **31 de agosto de 2026**, las apps nuevas y las actualizaciones deben apuntar a Android 16 (API 36) o superior; Wear OS y Android Automotive tienen una exigencia menor, y TV y XR otra. A hoy esa fecha ya pasó.

## Lo que dice el repo (no verificado contra Google)
Todo lo que sigue es lo que afirma el repo, que lo fecha entre agosto y diciembre de 2026. Es útil como lista de qué investigar, no como autoridad.
- **Escalera de sanciones de cuatro niveles:** rechazo, retiro, suspensión y cierre de cuenta. A diferencia de Apple, Google escala contra la **cuenta del desarrollador**, no solo contra la app: rechazos repetidos pueden terminar en suspensión, y tras un cierre, abrir otra cuenta provoca otro cierre.
- **Causa número uno de rechazo:** una declaración Data Safety que no coincide con lo que la app hace de verdad en ejecución, incluidos todos los SDK de terceros. La mayoría de los rechazos no son por una función prohibida sino por una **diferencia entre lo declarado y lo real**.
- **El tipo de cuenta importa desde el día uno.** Según el repo, desde el 30 de septiembre de 2026 hace falta cuenta de organización (con número D-U-N-S) para apps de productos financieros, salud, VPN y gobierno; cambiar después es un traslado de propiedad con 7 días de espera. También habría que registrar cada nombre de paquete en Play Console por la verificación de desarrolladores.
- **Pagos:** un enlace dentro de la app a Ko-fi, Patreon, GitHub Sponsors o una donación de PayPal contraviene la política de pagos (solo una organización benéfica exenta de impuestos puede saltarse la facturación de Play). Las apps de código abierto suelen caer acá. Los contracargos desde agosto de 2026 corren por cuenta del desarrollador si la app no atiende la notificación de revisión de reembolso.
- **Listado, contenido y cuestionarios:** hace falta el cuestionario de clasificación (IARC); las apps sin clasificar no se permiten.
- **IA:** la política de datos de usuario cubre integraciones de IA de terceros (aviso y consentimiento); las apps generativas necesitan cuenta de prueba, moderación de entrada y salida y evidencia en las notas de revisión.
- **Calendario que declara el repo (confirmar en la fuente antes de actuar):**

| Cuándo | Qué |
|---|---|
| 2027-01 | Comienzo global de las protecciones de verificación de desarrolladores |
| 2027-01-27 | Apps que apuntan a API 37: selector de contactos en vez de READ_CONTACTS; READ_CALL_LOG deja de valer para verificar teléfonos |
| 2027-02-01 | Declaración de comerciante o no comerciante para toda cuenta activa (leyes de la UE y el Reino Unido) |
| 2027-02 | Calidad técnica: R8 al 25 % mínimo en subidas con más de 10 MB de DEX, y límites de memoria |
| 2027-04 | Restaurar credenciales en un dispositivo nuevo; nivel 3 en plegables y tres capturas de plegable |
| 2027-08 | Apuntar a API 37 (Android 17); Billing Library 8 para todas las apps (31 de agosto) |

### Las 39 reglas de Android del repo
Cada una trae qué la dispara, cómo se arregla y qué buscar en el código. Orden: más grave primero. Detalle en `references/rules/android.md`.

| ID | Título | Gravedad |
|---|---|---|
| `ANDROID-HEALTH-PERMISSIONS` | Health or fitness data access without Health Connect declaration | critical |
| `ANDROID-USER-DATA-DISCLOSURE` | Missing prominent disclosure for sensitive user data | critical |
| `GOOGLE-ANON-CHAT-MINOR-BLOCK` | Random or anonymous chat app without minor blocking and child-safety standards | critical |
| `GOOGLE-DATASAFETY-MISMATCH` | Data Safety form does not match runtime behavior | critical |
| `GOOGLE-FAMILIES-AD-SDK` | Non compliant ad SDK in a child targeted app | critical |
| `GOOGLE-GENAI-NCII-CONTROLS` | Generative image or video app without NCII safeguards and a full-access test account | critical |
| `GOOGLE-ORG-REGISTRATION-REQUIRED` | Regulated-category app published from a personal developer account | critical |
| `GOOGLE-PERM-ACCESSIBILITY-MISUSE` | AccessibilityService used for non accessibility purposes | critical |
| `GOOGLE-PERM-ALL-FILES` | All files access without a qualifying use case | critical |
| `GOOGLE-PERM-BACKGROUND-LOCATION` | Background location without a qualifying core feature | critical |
| `GOOGLE-PERM-SMS-CALLLOG` | SMS or Call Log without an approved core use case | critical |
| `GOOGLE-PLAY-AGE-SIGNALS-MISUSE` | Misuse of Play Age Signals API | critical |
| `GOOGLE-PLAY-APP-REGISTRATION-MISSING` | Play app package name not registered for developer verification | critical |
| `GOOGLE-TARGET-API` | App does not target the current required API level | critical |
| `ANDROID-64BIT-ABI-MISSING` | 32-bit native ABI without a 64-bit build | high |
| `ANDROID-ADVERTISING-ID` | Google Play Advertising ID usage without disclosure or opt-out | high |
| `ANDROID-DYNAMIC-CODE-LOADING` | Dynamic code loading at runtime | high |
| `ANDROID-FGS-SPECIAL-USE-UNDECLARED` | specialUse foreground service without a subtype | high |
| `ANDROID-INSECURE-BACKUP` | Android backup is enabled without filtering sensitive data | high |
| `ANDROID-LOCAL-NETWORK-PERMISSION` | Local network access without the ACCESS_LOCAL_NETWORK runtime permission | high |
| `ANDROID-OVERLAY-TAPJACKING` | System overlay permission, a tapjacking and malware signal | high |
| `ANDROID-QUERY-ALL-PACKAGES` | QUERY_ALL_PACKAGES without a permitted use case | high |
| `ANDROID-R8-OPTIMIZATION-MISSING` | Release build not optimized, shrunk, or obfuscated | high |
| `ANDROID-RUNTIME-PERMISSIONS` | Sensitive runtime permissions requested without validation | high |
| `GOOGLE-12-TESTER-RULE` | New personal account without the closed test | high |
| `GOOGLE-AGENTIC-DIGITAL-PURCHASE` | Digital purchase through an AI or agent outside Play Billing | high |
| `GOOGLE-CONTACTS-PICKER-REQUIRED` | READ_CONTACTS requested where the Contact Picker is sufficient | high |
| `GOOGLE-FGS-GEOFENCE-REMOVED` | Foreground service used for geofencing | high |
| `GOOGLE-LOCATION-BUTTON-SCOPE` | Location requested without the Android location button scope | high |
| `GOOGLE-MISLEADING-LISTING` | Listing claims a feature the app lacks | high |
| `GOOGLE-PAYMENTS-DONATION-LINK` | In-app donation link to a payment page outside Play billing | high |
| `GOOGLE-PHOTO-VIDEO-PERMISSIONS-DECLARATION` | READ_MEDIA_IMAGES or READ_MEDIA_VIDEO declared without the Android photo picker | high |
| `GOOGLE-UNRATED-APP-BANNED` | App published or updated with no content rating | high |
| `ANDROID-ACCESSIBILITY-FONTSCALING` | Font scaling disabled due to dp text sizing | medium |
| `ANDROID-ACCESSIBILITY-HIGHCONTRAST` | Hardcoded colors ignoring high contrast settings | medium |
| `ANDROID-ACCESSIBILITY-SCANNER` | Touch target sizes below 48dp | medium |
| `ANDROID-ACCESSIBILITY-TALKBACK` | TalkBack support missing or disabled | medium |
| `GOOGLE-ADAPTIVE-TIER3-ORIENTATION-LOCK` | Fixed orientation or resize opt-out on a foldable | medium |
| `GOOGLE-PLAY-CHARGEBACK-LIABILITY` | Play billing without chargeback dispute handling (developer now bears the cost) | medium |

## Dónde está cada cosa (enlaces fijados al commit `ad37ccf`)
| Qué | Enlace |
|---|---|
| Mapa de rechazos y sanciones de Google Play, con el calendario 2026-2027 (31 KB) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/docs/GOOGLE-PLAY.md |
| Las 39 reglas de Android con señales de detección (43 KB) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/references/rules/android.md |
| Lista previa al envío, incluida la preparación de la cuenta (24 KB) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/docs/PRE-SUBMISSION-CHECKLIST.md |
| Qué prueba un escaneo y qué sigue necesitando a una persona (14 KB) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/docs/WHAT-THE-SCAN-PROVES.md |
| Seguimiento de requisitos de Android, generado por script (26 KB) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/docs/ANDROID-POLICY-MIGRATION.md |
| Seguridad móvil | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/docs/MOBILE-SECURITY-2026.md |
| Marcos multiplataforma (Flutter, React Native, Expo y otros) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/docs/CROSS-PLATFORM-FRAMEWORKS.md |
| Patrones que ya codificó la comunidad (Play Policy Insights, lints, informe previo al lanzamiento) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/docs/OPEN-SOURCE-PATTERNS.md |
| Datos máquina-legibles de los patrones de rechazo (118 KB) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/data/rejection-patterns.json |
| Monitor de requisitos de Android (script) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/scripts/monitor-android.py |
| Guardia previa al envío (script de shell de 448 KB: no se lee entero) | https://github.com/mjmirza/app-store-compliance/blob/ad37ccff08d6aeb3d0eb7eeb8ab4e8145412eade/agent-os/hooks/app-store-compliance-guard.sh |

## Lo que dicen pero no verificamos
- Que los 128 patrones y los 117 plazos del repo sean correctos y estén al día, y todas las fechas futuras de arriba. Solo contrasté las dos de la sección verificada.
- Que la guardia detecte lo que dice detectar, y su afirmación de que no envía nada fuera de la máquina. No ejecuté ningún script.
- Licencia: es la OpenRoots ORA 2.3, no abierta en el sentido habitual (gratis para personas y hasta 20 millones de dólares de ingresos; sin permiso de entrenamiento de IA). Por eso esta nota resume y enlaza, y no copia el contenido del repo.

## Cómo usarlo
1. **Antes de escribir la primera app:** leer `docs/GOOGLE-PLAY.md` y decidir el tipo de cuenta. Si la app toca finanzas, salud o VPN, la cuenta debería ser de organización desde el principio.
2. **Poner en el calendario los 14 días de prueba cerrada** (12 testers con opt-in continuo) antes de la fecha de lanzamiento, si la cuenta es personal.
3. **Apuntar a API 36 o superior** y revisar la API de destino cada año.
4. **Declarar Data Safety auditando cada SDK**: hacer la lista de lo que la app envía y comprobarla contra el formulario antes de subir.
5. **Con un agente local:** `android.md` tiene 43 KB, demasiado para cargarlo entero en un contexto chico. Está ordenado por ID y cada regla trae sus «Detection signals»: buscar la regla por ID (con `grep`) y cargar solo esa.
6. **Probar la guardia solo en una carpeta de prueba y sin el instalador global** (ver `referencia.json`: `app-store-compliance`).
