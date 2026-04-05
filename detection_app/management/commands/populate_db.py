from django.core.management.base import BaseCommand
from detection_app.models import SkinDisease

class Command(BaseCommand):
    help = 'Populate the database with initial data'

    def handle(self, *args, **kwargs):
        # Add initial data for Acne
        SkinDisease.objects.create(
            name='Acne',
            description='Acne is caused by clogged hair follicles and oil (sebum) that blocks the pores.',
            image='disease_images/acne/image1.png'  # Update with the actual path to the image
        )
        SkinDisease.objects.create(
            name='Acne',
            description='Acne is caused by clogged hair follicles and oil (sebum) that blocks the pores.',
            image='disease_images/acne/image2.png'  # Update with the actual path to the image
        )
        SkinDisease.objects.create(
            name='Acne',
            description='Acne is caused by clogged hair follicles and oil (sebum) that blocks the pores.',
            image='disease_images/acne/image3.png'  # Update with the actual path to the image
        )

        # Add initial data for Rosacea
        SkinDisease.objects.create(
            name='Rosacea',
            description='Rosacea is caused by a combination of hereditary and environmental factors.',
            image='disease_images/rosacea/image1.png'  # Update with the actual path to the image
        )
        SkinDisease.objects.create(
            name='Rosacea',
            description='Rosacea is caused by a combination of hereditary and environmental factors.',
            image='disease_images/rosacea/image2.png'  # Update with the actual path to the image
        )
        SkinDisease.objects.create(
            name='Rosacea',
            description='Rosacea is caused by a combination of hereditary and environmental factors.',
            image='disease_images/rosacea/image3.png'  # Update with the actual path to the image
        )

        # Add initial data for Melanoma
        SkinDisease.objects.create(
            name='Melanoma',
            description='Melanoma is caused by mutations in the DNA of skin cells, often due to UV radiation.',
            image='disease_images/melanoma/image1.png'  # Update with the actual path to the image
        )
        SkinDisease.objects.create(
            name='Melanoma',
            description='Melanoma is caused by mutations in the DNA of skin cells, often due to UV radiation.',
            image='disease_images/melanoma/image2.png'  # Update with the actual path to the image
        )
        SkinDisease.objects.create(
            name='Melanoma',
            description='Melanoma is caused by mutations in the DNA of skin cells, often due to UV radiation.',
            image='disease_images/melanoma/image3.png'  # Update with the actual path to the image
        )

        self.stdout.write(self.style.SUCCESS('Database populated successfully'))