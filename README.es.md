<div align="center">

![BobZ MegaPack CONMEBOL](bobz-conmebol.png)

# BobZ Expansion

**PES 2021 · Football Life · Powered by FL ModStudio**

![Native C](https://img.shields.io/badge/Native-C-166534) ![Football Life](https://img.shields.io/badge/Football_Life-2027-164e63) [![Discord](https://img.shields.io/badge/Discord-FL_Mod_Studio-5865F2)](https://discord.gg/StQqtk3G3M)

[English](README.md) · [Português do Brasil](README.pt-BR.md) · [Español](README.es.md)

**[▶ Jugar al MegaPack](https://discord.gg/StQqtk3G3M)　·　[⌘ Crear tus propias ligas](WORLD.md)　·　[Primera liga · tutorial sin el juego](LAB.es.md)**

[Compilar siete DLL con archivos locales](host/NATIVE.md) · [Calendario](calendar/README.md) · [Guardado de la copa](persistence/README.md)

[Ligas estatales y Copa Verde](native/BRAZIL.md) · [Integración del motor](native/HOST.md) · [Compilar el motor de competiciones sin abrir el juego](host/README.md) · [Cambio de temporada](calendar/SEASON.md)

</div>

[Matriz de componentes y validación](COMPONENTS.md) · [Adaptación para Studio 0.5.0](studio050/README.md) · [Compatibilidad con Studio 0.5.0](runtime/COMPATIBILITY.md) · [Revisión de la temporada](calendar/REPLAY.md)

## De las ligas estatales a las copas continentales

¿Cómo se asigna una plaza nacional si el campeón estatal ya jugará en una división superior la próxima temporada? Preguntas así guiaron el desarrollo del MegaPack CONMEBOL. BobZ Expansion comparte las reglas y el código de esas decisiones para que otros creadores puedan construir sus propias pirámides.

| Competiciones en el mundo | Clubes de BobZ CONMEBOL | Países de la expansión | Sistemas estatales brasileños |
|---:|---:|---:|---:|
| **478** | **2.593** | 10 | 27 |

El mundo completo reúne **7.494 clubes**. BobZ MegaPack CONMEBOL aporta **2.593** en diez países. Los otros **4.901** provienen del **GigaPack de [Matozanato](https://github.com/Matozanato)**.

**Argentina · Bolivia · Brasil · Chile · Colombia · Ecuador · Paraguay · Perú · Uruguay · Venezuela**

## Primeros pasos

| Quiero | Guía | Primera tarea |
|---|---|---|
| Crear un país jugable | [Mundo](WORLD.md) | Vincula clubes a una liga e incorpora una división inferior. |
| Ejecutar las reglas en C | [Motor](native/README.md) | Compila season.c y observa cómo 27 listas estatales alimentan la Série D de 96 clubes. |
| Comparar formatos nacionales | [CONMEBOL](countries/README.md) | Examina la clasificación y la renovación de participantes en los diez países. |
| Ampliar la capacidad | [IDs](capacity/README.md) · [Motor](ENGINE.md) | Revisa los límites de identificadores, perfiles de crecimiento, registros y carreras. |
| Comparar bases y examinar archivos de marcadores | [Herramientas locales](utilities/README.md) | Revisar coincidencias ambiguas y probar la conversión de texturas con datos ficticios. |
| Rendimiento y consulta de plantillas | [FL26Perf](performance/README.md) · [LoadingFix](loading/README.md) · [PK32Fix](pk32/README.md) | [Audio del menú](utilities/audio/README.md) |
| Carrera | [Ascenso](chain/README.md) · [Menús](career/README.md) | [Año en pantalla](year/README.md) · [Partes del cuerpo](body/README.md) |
| Explorar fichajes | [Realistic Master League Market](https://github.com/BobZ96/Realistic-Master-League-Market) | Estudia los modelos experimentales de presupuesto, valoración y fichajes. |

## De FL Mod Studio a BobZ Expansion

[Matozanato y el equipo de FL Mod Studio](https://github.com/Matozanato/FootballLife-new-leagues) desarrollaron el editor, el generador de mundos y la base de ejecución para añadir ligas a Football Life. [BobZ96](https://github.com/BobZ96) empezó por la pirámide brasileña y amplió el trabajo a Sudamérica. Compartimos los mecanismos para que cada comunidad pueda elegir sus reglamentos y datos.

### Qué ampliamos

| Sistema | Base de FL Mod Studio | Aporte de BobZ |
|---|---|---|
| Pirámide | Editor, archivo del mundo y enlaces entre divisiones | Sistemas estatales paralelos que clasifican a una Série D de 96 clubes |
| Copas | Plantillas de reglamento y ejecución de fases | Copa de Brasil de 128 clubes, filtros regionales y reasignación de plazas |
| Clasificación | Listas de acceso de ligas y copas | Participantes iniciales, control de duplicados y rutas alternativas a las copas continentales |
| Capacidad | La revisión utilizada acepta 1024 claves de competición en modo ampliado | Diseño de 4096 claves, ordenación ampliada y 262144 perfiles de desarrollo por ID |

**[Reglamentos](native/README.md#reproduce-the-pyramid) · [Copa nacional](native/README.md#build-the-nine-round-cup) · [Clasificación continental](countries/README.md#libertadores-and-sudamericana) · [Cambio de temporada](countries/README.md#installation-and-season-acceptance)**

[Validar la base de datos](capacity/AUDIT.md) · [Mundial e Intercontinental](countries/WORLD_CUPS.md) · [Localías de la Conference League](runtime/SWISS.md)

~~~mermaid
flowchart TD
 A["Clasificación estatal"] --> B["Clubes elegibles"]
 B --> C["Série D"]
 B --> D["Copas regionales"]
 B --> E["Copa do Brasil"]
 F["Clasificación nacional"] --> G["Plazas continentales"]
 G --> H["Libertadores"]
 G --> I["Sudamericana"]
~~~

El ejemplo brasileño combina clasificatorios estatales, una Copa do Brasil con 128 clubes y exclusiones en las copas regionales. Las plazas continentales dependen del país y la temporada. Los módulos C funcionan por separado. No sustituyas las DLL completas del juego por estos módulos. Consulta cada guía para identificar las integraciones pendientes.

## Realistic Master League Market

¿Qué puede gastar un club tras ascender? El [proyecto de mercado](https://github.com/BobZ96/Realistic-Master-League-Market/blob/main/README.es.md) investiga cómo los salarios, la reputación y los minutos jugados afectan a los fichajes y las renovaciones. Seis módulos nativos están disponibles como código experimental. El equilibrio financiero y los efectos a largo plazo siguen en evaluación.

## Descargas y soporte

Para descargar el **MegaPack CONMEBOL**, busca en [Discord](https://discord.gg/StQqtk3G3M) el último anuncio para Football Life 2027. Comprueba la versión base, todas las partes del paquete y el orden de las actualizaciones. Download ZIP en GitHub solo contiene el código para desarrolladores.

Elige una de las tres primeras ediciones. El SAVE es opcional en las tres. Consulta la disponibilidad y las versiones compatibles en el anuncio actual de Discord.

| Paquete | Cuándo elegirlo |
|---|---|
| **01 · All-in-One** | Instalación independiente de Football Life 2027 con todos los mods incluidos, rostros y estadios. |
| **02 · Essential Pack** | Para quienes ya tienen una instalación compatible de Football Life 2027. Incluye la base de datos, módulos esenciales, logotipos, escudos y uniformes. |
| **03 · All-in-One Lite** | Instalación independiente sin los rostros ni los estadios adicionales. |
| **04 · Face Pack** | Rostros opcionales para la edición 03. Instala Lite primero. |
| **05 · Stadium Pack** | Estadios opcionales para la edición 03. Instala Lite primero. |
| **06 · SAVE EDIT** | Solo el EDIT y su archivo .fl26x. Requiere la base de datos compatible del MegaPack. Haz una copia de tus ediciones antes de instalar. |

Para recibir ayuda como jugador, usa Discord. Para informar de un problema de código, incluye un ejemplo ficticio según la [guía de contribución](CONTRIBUTING.md).

## Créditos y condiciones

| Colaborador | Aporte e influencia |
| --- | --- |
| [BobZ96](https://github.com/BobZ96) | Arquitectura e integración |
| [Matozanato](https://github.com/Matozanato) · FL Mod Studio | Editor, creación de mundos y ejecución en el juego |
| [Nissin / nissindiaz](https://github.com/nissindiaz) | Copas de reglamento único, Séries C/D, cuadros y paneles de fases |
| [Pedro Mendes](https://github.com/Pmendes38) | Aportes y apoyo al proyecto · [FL26PK32Fix](pk32/README.md) |
| juce · nesa24 | Sider 7 |
| Crow / KonEllin | Investigación del avance rápido |
| SmokePatch | Football Life |
| GigaPack | FL Mod Studio · GigaPack 1.0 |

Conserva los créditos y la marca. FL Mod Studio y sus versiones modificadas deben seguir siendo gratuitos. Proyecto independiente sin afiliación oficial con KONAMI ni CONMEBOL.

[FL Mod Studio License](LICENSE) · [MIT](LICENSE-MIT) · [NOTICE](NOTICE.md)
