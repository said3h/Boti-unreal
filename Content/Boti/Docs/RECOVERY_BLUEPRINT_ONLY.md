# Recuperacion temporal Blueprint-only

El proyecto se recupero temporalmente como proyecto Blueprint para evitar el error de compilacion C++ al abrir `Boti.uproject`.

## Que se desactivo

- Se elimino la seccion `Modules` de `Boti.uproject`.
- La carpeta `Source/` se movio a `_Source_Disabled_Backup/`.
- El sistema C++ de Scrap Metal queda aparcado temporalmente.

## Backups

Antes de cambiar nada se creo una copia en:

`_RecoveryBackup_20260516-150746`

Incluye:

- `Source/`
- `Config/`
- `Boti.uproject`

## Que se mantuvo intacto

- `Content/`
- `Content/Boti/`
- `M_Boti_Industrial_Arena`
- `BP_BotiCharacter`
- `BP_BotiGameMode`
- Materiales y documentacion existente

## Estado esperado

`Boti.uproject` debe abrir en Unreal Engine 5.7 como proyecto Blueprint, sin intentar compilar el modulo C++ `Boti`.

No reactivar `Source/` ni la seccion `Modules` hasta que se decida volver a trabajar el C++ con el entorno de compilacion arreglado.
