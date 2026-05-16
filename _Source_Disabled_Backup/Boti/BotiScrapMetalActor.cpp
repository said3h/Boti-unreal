#include "Boti/BotiScrapMetalActor.h"
#include "Components/StaticMeshComponent.h"
#include "Components/PointLightComponent.h"
#include "Components/SphereComponent.h"
#include "Engine/Engine.h"
#include "Boti/BotiGameInstance.h"
#include "Kismet/GameplayStatics.h"

ABotiScrapMetalActor::ABotiScrapMetalActor()
{
	PrimaryActorTick.bCanEverTick = false;

	ScrapMesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("ScrapMesh"));
	RootComponent = ScrapMesh;
	ScrapMesh->SetCollisionEnabled(ECollisionEnabled::QueryOnly);
	ScrapMesh->SetCollisionResponseToAllChannels(ECR_Ignore);
	ScrapMesh->SetCollisionResponseToChannel(ECC_Pawn, ECR_Overlap);

	ScrapLight = CreateDefaultSubobject<UPointLightComponent>(TEXT("ScrapLight"));
	ScrapLight->SetupAttachment(ScrapMesh);
	ScrapLight->SetLightColor(FColor(20, 180, 220));
	ScrapLight->SetIntensity(45.0f);
	ScrapLight->SetAttenuationRadius(180.0f);
	ScrapLight->SetSourceRadius(30.0f);

	ScrapCollision = CreateDefaultSubobject<USphereComponent>(TEXT("ScrapCollision"));
	ScrapCollision->SetupAttachment(ScrapMesh);
	ScrapCollision->SetSphereRadius(150.0f);
	ScrapCollision->SetCollisionEnabled(ECollisionEnabled::QueryOnly);
	ScrapCollision->SetCollisionResponseToAllChannels(ECR_Ignore);
	ScrapCollision->SetCollisionResponseToChannel(ECC_Pawn, ECR_Overlap);
	ScrapCollision->SetGenerateOverlapEvents(true);

	ScrapCollision->OnComponentBeginOverlap.AddDynamic(this, &ABotiScrapMetalActor::OnOverlapBegin);
	ScrapCollision->OnComponentEndOverlap.AddDynamic(this, &ABotiScrapMetalActor::OnOverlapEnd);

	Tags.Add(FName("ScrapMetal"));
}

void ABotiScrapMetalActor::BeginPlay()
{
	Super::BeginPlay();

	if (ScrapMesh && ScrapMesh->GetStaticMesh())
	{
		ScrapMesh->SetMaterial(0, nullptr);
	}
}

void ABotiScrapMetalActor::OnOverlapBegin(
	UPrimitiveComponent* OverlappedComp,
	AActor* OtherActor,
	UPrimitiveComponent* OtherComp,
	int32 OtherBodyIndex,
	bool bFromSweep,
	const FHitResult& SweepResult)
{
	if (!OtherActor || !OtherActor->ActorHasTag(FName("CanCollectScrap")))
	{
		return;
	}
	bPlayerIsNear = true;
	GEngine->AddOnScreenDebugMessage(-1, 2.0f, FColor::Cyan, TEXT("Press E to collect Scrap Metal"));
}

void ABotiScrapMetalActor::OnOverlapEnd(
	UPrimitiveComponent* OverlappedComp,
	AActor* OtherActor,
	UPrimitiveComponent* OtherComp,
	int32 OtherBodyIndex)
{
	if (!OtherActor)
	{
		return;
	}
	if (bPlayerIsNear)
	{
		bPlayerIsNear = false;
		GEngine->AddOnScreenDebugMessage(-1, 1.0f, FColor::Cyan, TEXT(""));
	}
}

void ABotiScrapMetalActor::Collect()
{
	if (!bPlayerIsNear)
	{
		return;
	}

	UGameInstance* GameInst = UGameplayStatics::GetGameInstance(GetWorld());
	if (GameInst)
	{
		UBotiGameInstance* BotiGI = Cast<UBotiGameInstance>(GameInst);
		if (BotiGI)
		{
			BotiGI->ScrapMetalCount++;
			GEngine->AddOnScreenDebugMessage(-1, 3.0f, FColor::Yellow,
				FString::Printf(TEXT("Scrap Metal: %d"), BotiGI->ScrapMetalCount));
		}
	}

	Destroy();
}
