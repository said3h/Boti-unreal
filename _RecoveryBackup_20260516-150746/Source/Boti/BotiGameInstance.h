#pragma once

#include "CoreMinimal.h"
#include "Engine/GameInstance.h"
#include "BotiGameInstance.generated.h"

UCLASS()
class BOTI_API UBotiGameInstance : public UGameInstance
{
	GENERATED_BODY()

public:
	UBotiGameInstance() : ScrapMetalCount(0) {}

	UPROPERTY(VisibleAnywhere, Category = "Scrap Metal")
	int32 ScrapMetalCount;
};
