# Boti - Primera zona jugable

Este proyecto contiene una primera arena jugable básica para **Boti**, pensada como zona inicial de prueba en Unreal Engine.

## Qué se creó

- Un mapa llamado `M_Boti_Industrial_Arena`.
- Una arena industrial de `50 x 50 metros`.
- Suelo industrial oscuro.
- Muros bajos de límite.
- Bloques y obstáculos simples.
- Contenedores básicos.
- Pasillos de prueba para exploración.
- Una plataforma central preparada visualmente como futura zona de control.
- Iluminación fría sci-fi.
- Luces rojas industriales.
- Niebla ligera para ambiente abandonado.
- Un `PlayerStart` para poder pulsar Play directamente.
- Materiales básicos para suelo, metal, contenedores y luces rojas.

No se añadieron enemigos, armas, crafting ni sistemas complejos.

## Estructura de carpetas

Dentro de `Content/Boti` se preparó esta estructura:

- `Maps`: mapas jugables de Boti.
- `Blueprints`: futuros Blueprints propios del juego.
- `Materials`: materiales básicos del prototipo.
- `Props`: futuros objetos y decoración.
- `Characters`: futuros personajes y robots.
- `UI`: futura interfaz.
- `Docs`: documentación del proyecto.

## Cómo abrir el mapa

1. Abre el proyecto `Boti.uproject` con Unreal Engine 5.7.
2. El proyecto está configurado para abrir `M_Boti_Industrial_Arena` como mapa inicial.
3. Si necesitas abrirlo manualmente, entra en `Content/Boti/Maps`.
4. Abre el mapa `M_Boti_Industrial_Arena`.

## Cómo probarlo

1. Con el mapa abierto, pulsa `Play`.
2. Unreal usará el GameMode de la plantilla Third Person.
3. El personaje aparecerá en la arena desde `PlayerStart_Boti_Test`.
4. Camina por la zona para revisar escala, obstáculos, pasillos, iluminación y ambiente.

## Escala usada

- `1 metro = 100 Unreal Units`.
- La arena mide `5000 x 5000 Unreal Units`, equivalente a `50 x 50 metros`.
- Los muros bajos miden aproximadamente `1.6 metros`.
- El diseño está preparado para un personaje de alrededor de `1 a 1.2 metros`, aunque por ahora se reutiliza el personaje de prueba de la plantilla.
