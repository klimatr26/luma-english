# Luma English 1.1.3 · corrección de la exportación CSV

La exportación del historial antepone un apóstrofo si una celda comienza con
un tabulador, un retorno de carro o un salto de línea. Se amplía así la protección
que ya se aplicaba a los prefijos `=`, `+`, `-` y `@` al abrir el CSV en una hoja
de cálculo. El cambio se aplica al serializar el CSV. El texto guardado en SQLite
y la exportación JSON conservan el contenido del estudiante.

La prueba de regresión D08 exporta celdas con los tres caracteres iniciales,
comillas y texto ordinario. También comprueba que la exportación no cambie
el texto guardado. Pasaron 39 pruebas del núcleo, 48 del runtime compartido y
20 de Avalonia en modo headless. Estas pruebas usan datos sintéticos.

Se generaron un ZIP para Windows x64 y APK para Android ARM64 y x86_64.
Los APK usan el mismo identificador y certificado de la versión 1.1.2.
El código de versión Android subió a 100103 para la actualización.
El registro indica los tamaños, las huellas SHA-256 y las verificaciones
de cada paquete.

[Exportador](../Course.Core/CourseStore.cs) · [Prueba](../Course.Tests/Program.cs) · [Verificación y huellas](evidence/csv-export-20261128/release-verification.json) · [Descargas de 1.1.3](https://github.com/klimatr26/luma-english/releases/tag/v1.1.3-thesis-r1)

Las mediciones de la tesis corresponden a las versiones indicadas en cada
informe. La [entrega 1.1.2](https://github.com/klimatr26/luma-english/releases/tag/v1.1.2-thesis-r1)
conserva los paquetes de referencia de esas pruebas.
