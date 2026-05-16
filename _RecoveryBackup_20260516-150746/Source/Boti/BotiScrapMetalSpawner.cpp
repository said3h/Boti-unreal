#include "Boti/BotiScrapMetalSpawner.h"
#include "Boti/BotiScrapMetalActor.h"
#include "Kismet/GameplayStatics.h"

ABotiScrapMetalSpawner::ABotiScrapMetalSpawner()
{
	PrimaryActorTick.bCanEverTick = false;

	SpawnLocations = {
		FVector(-1600, -1400, 25),
		FVector(-1000, -900, 25),
		FVector(-500, -500, 25),
		FVector(0, 0, 60),
		FVector(600, -800, 25),
		FVector(-800, 400, 25),
		FVector(800, 300, 25),
		FVector(1500, 1400, 25),
		FVector(1900, 1000, 25),
		FVector(1200, 1800, 25),
	};
}

void ABotiScrapMetalSpawner::BeginPlay()
{
	Super::BeginPlay();

	if (ScrapMetalClass)
	{
		for (int32 i = 0; i < SpawnLocations.Num(); ++i)
		{
			FVector Loc = SpawnLocations[i];
			FRotator Rot(0, i * 36, 0);

			FActorSpawnParameters Params;
			Params.SpawnCollisionHandlingOverride =
				ESpawnActorCollisionHandlingMethod::AlwaysSpawn;

			ABotiScrapMetalActor* Spawned =
				GetWorld()->SpawnActor<ABotiScrapMetalActor>(
					ScrapMetalClass, Loc, Rot, Params);
		}
	}
}
