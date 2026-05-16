#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "BotiScrapMetalSpawner.generated.h"

UCLASS()
class BOTI_API ABotiScrapMetalSpawner : public AActor
{
	GENERATED_BODY()

public:
	ABotiScrapMetalSpawner();

protected:
	virtual void BeginPlay() override;

private:
	UPROPERTY(EditDefaultsOnly, Category = "Scrap Metal")
	TSubclassOf<class ABotiScrapMetalActor> ScrapMetalClass;

	UPROPERTY(EditDefaultsOnly, Category = "Scrap Metal")
	TArray<FVector> SpawnLocations;
};