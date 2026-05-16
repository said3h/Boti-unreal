#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "BotiCharacter.generated.h"

UCLASS()
class BOTI_API ABotiCharacter : public ACharacter
{
	GENERATED_BODY()

public:
	ABotiCharacter();

protected:
	virtual void BeginPlay() override;
	virtual void Tick(float DeltaTime) override;
	virtual void SetupPlayerInputComponent(class UInputComponent* PlayerInputComponent) override;

private:
	void OnPressedE();

	AActor* FindNearestScrapMetal();

	TObjectPtr<APlayerController> PlayerController;
	AActor* NearestScrapActor = nullptr;
};
