#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "BotiScrapMetalActor.generated.h"

class UPointLightComponent;
class USphereComponent;

UCLASS()
class BOTI_API ABotiScrapMetalActor : public AActor
{
	GENERATED_BODY()

public:
	ABotiScrapMetalActor();

protected:
	virtual void BeginPlay() override;

public:
	UFUNCTION(BlueprintCallable)
	void Collect();

protected:
	UFUNCTION()
	void OnOverlapBegin(UPrimitiveComponent* OverlappedComp, AActor* OtherActor,
		UPrimitiveComponent* OtherComp, int32 OtherBodyIndex,
		bool bFromSweep, const FHitResult& SweepResult);

	UFUNCTION()
	void OnOverlapEnd(UPrimitiveComponent* OverlappedComp, AActor* OtherActor,
		UPrimitiveComponent* OtherComp, int32 OtherBodyIndex);

	UPROPERTY(VisibleAnywhere, Category = "Scrap Metal")
	TObjectPtr<UStaticMeshComponent> ScrapMesh;

	UPROPERTY(VisibleAnywhere, Category = "Scrap Metal")
	TObjectPtr<UPointLightComponent> ScrapLight;

	UPROPERTY(VisibleAnywhere, Category = "Scrap Metal")
	TObjectPtr<USphereComponent> ScrapCollision;

	bool bPlayerIsNear = false;
};
