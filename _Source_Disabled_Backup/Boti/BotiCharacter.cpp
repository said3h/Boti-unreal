#include "Boti/BotiCharacter.h"
#include "Boti/BotiScrapMetalActor.h"
#include "Boti/BotiGameInstance.h"
#include "Components/CapsuleComponent.h"
#include "Components/InputComponent.h"
#include "Engine/Engine.h"
#include "Engine/OverlapResult.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "WorldCollision.h"

ABotiCharacter::ABotiCharacter()
{
	PrimaryActorTick.bCanEverTick = true;
}

void ABotiCharacter::BeginPlay()
{
	Super::BeginPlay();

	Tags.Add(FName("CanCollectScrap"));

	PlayerController = UGameplayStatics::GetPlayerController(this, 0);

}

void ABotiCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);
	PlayerInputComponent->BindAction("Interact", IE_Pressed, this, &ABotiCharacter::OnPressedE);
}

AActor* ABotiCharacter::FindNearestScrapMetal()
{
	TArray<FOverlapResult> Overlaps;
	FCollisionQueryParams Params;
	Params.AddIgnoredActor(this);

	FCollisionShape Sphere;
	Sphere.SetSphere(200.0f);

	bool bHit = GetWorld()->OverlapMultiByChannel(
		Overlaps,
		GetActorLocation(),
		FQuat::Identity,
		ECC_Pawn,
		Sphere,
		Params
	);

	if (!bHit)
	{
		return nullptr;
	}

	AActor* Nearest = nullptr;
	float NearestDistSq = FLT_MAX;

	for (const FOverlapResult& Result : Overlaps)
	{
		AActor* Actor = Result.GetActor();
		if (!Actor || !Actor->ActorHasTag(FName("ScrapMetal")))
		{
			continue;
		}

		float DistSq = (Actor->GetActorLocation() - GetActorLocation()).SizeSquared();
		if (DistSq < NearestDistSq)
		{
			NearestDistSq = DistSq;
			Nearest = Actor;
		}
	}

	return Nearest;
}

void ABotiCharacter::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);

	AActor* Current = FindNearestScrapMetal();

	if (Current != NearestScrapActor)
	{
		if (NearestScrapActor)
		{
			GEngine->AddOnScreenDebugMessage(-1, 1.0f, FColor::Cyan, TEXT(""));
		}

		NearestScrapActor = Current;

		if (NearestScrapActor)
		{
			GEngine->AddOnScreenDebugMessage(-1, 2.0f, FColor::Cyan, TEXT("Press E to collect Scrap Metal"));
		}
	}
}

void ABotiCharacter::OnPressedE()
{
	if (!NearestScrapActor)
	{
		return;
	}

	ABotiScrapMetalActor* Scrap = Cast<ABotiScrapMetalActor>(NearestScrapActor);
	if (!Scrap)
	{
		return;
	}

	Scrap->Collect();
	NearestScrapActor = nullptr;
}
