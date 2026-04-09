"""
Management command to populate initial skin issues and recommendations
Run with: python manage.py populate_skin_data
"""

from django.core.management.base import BaseCommand
from image_processing.models import SkinIssue, SkincareRecommendation


class Command(BaseCommand):
    help = 'Populate initial skin issues and recommendations'

    def handle(self, *args, **options):
        # Define skin issues with descriptions
        issues_data = [
            {
                'name': 'acne',
                'display_name': 'Acne',
                'description': 'Acne is a common skin condition characterized by pimples, blackheads, and whiteheads. It occurs when hair follicles become clogged with dead skin cells and sebum.',
                'severity': 'moderate',
                'recommendations': [
                    {
                        'product_name': 'Salicylic Acid Cleanser',
                        'product_type': 'Facial Cleanser',
                        'description': 'Beta hydroxy acid (BHA) that penetrates pores to remove excess oil and dead skin cells.',
                        'ingredients': 'Salicylic Acid 2%, Water, Glycerin, Aloe Vera',
                        'usage_instructions': 'Apply to damp face in circular motions twice daily. Rinse thoroughly with lukewarm water.',
                        'price_range': '$15-25'
                    },
                    {
                        'product_name': 'Benzoyl Peroxide Treatment',
                        'product_type': 'Spot Treatment',
                        'description': 'Antibacterial treatment that kills acne-causing bacteria.',
                        'ingredients': 'Benzoyl Peroxide 5%, Aloe Vera',
                        'usage_instructions': 'Apply directly to acne spots. Start with once daily, increase to twice if tolerated.',
                        'price_range': '$10-20'
                    },
                    {
                        'product_name': 'Lightweight Acne Moisturizer',
                        'product_type': 'Moisturizer',
                        'description': 'Oil-free moisturizer designed for acne-prone skin.',
                        'ingredients': 'Niacinamide, Zinc, Hyaluronic Acid',
                        'usage_instructions': 'Apply to clean skin morning and evening.',
                        'price_range': '$20-35'
                    }
                ]
            },
            {
                'name': 'dark_spots',
                'display_name': 'Dark Spots',
                'description': 'Dark spots, also known as age spots or hyperpigmentation, are flat spots of increased pigmentation that typically appear on the face, neck, and hands.',
                'severity': 'mild',
                'recommendations': [
                    {
                        'product_name': 'Vitamin C Serum',
                        'product_type': 'Serum',
                        'description': 'Brightening serum that reduces appearance of dark spots and promotes even skin tone.',
                        'ingredients': 'Vitamin C 15%, Ferulic Acid, Vitamin E',
                        'usage_instructions': 'Apply 2-3 drops to clean skin before moisturizer.',
                        'price_range': '$30-50'
                    },
                    {
                        'product_name': 'Niacinamide Brightening Cream',
                        'product_type': 'Night Cream',
                        'description': 'Rich cream that lightens dark spots while you sleep.',
                        'ingredients': 'Niacinamide 5%, Kojic Acid, Licorice Extract',
                        'usage_instructions': 'Apply generously before bedtime.',
                        'price_range': '$25-40'
                    }
                ]
            },
            {
                'name': 'wrinkles',
                'display_name': 'Wrinkles',
                'description': 'Fine lines and wrinkles are a natural part of aging, caused by loss of elasticity and collagen in the skin.',
                'severity': 'mild',
                'recommendations': [
                    {
                        'product_name': 'Retinol Anti-Aging Cream',
                        'product_type': 'Night Cream',
                        'description': 'Powerful anti-aging cream that reduces fine lines and wrinkles.',
                        'ingredients': 'Retinol 0.3%, Hyaluronic Acid, Peptides',
                        'usage_instructions': 'Apply small amount at night. Start 2-3 times weekly, increase frequency as skin adjusts.',
                        'price_range': '$40-60'
                    },
                    {
                        'product_name': 'Peptide Complex Serum',
                        'product_type': 'Serum',
                        'description': 'Boosts collagen production and improves skin elasticity.',
                        'ingredients': 'Peptides, Matrixyl 3000, Hyaluronic Acid',
                        'usage_instructions': 'Apply morning and evening under moisturizer.',
                        'price_range': '$35-55'
                    }
                ]
            },
            {
                'name': 'dryness',
                'display_name': 'Dryness',
                'description': 'Dry skin lacks sufficient moisture and may feel tight, flaky, or uncomfortable. It can be caused by environmental factors or lack of proper hydration.',
                'severity': 'mild',
                'recommendations': [
                    {
                        'product_name': 'Hydrating Facial Moisturizer',
                        'product_type': 'Moisturizer',
                        'description': 'Rich moisturizer that provides deep hydration.',
                        'ingredients': 'Hyaluronic Acid, Ceramides, Glycerin',
                        'usage_instructions': 'Apply to clean, damp skin twice daily.',
                        'price_range': '$20-35'
                    },
                    {
                        'product_name': 'Hydrating Face Mask',
                        'product_type': 'Face Mask',
                        'description': 'Weekly treatment for intense hydration boost.',
                        'ingredients': 'Hyaluronic Acid, Honey, Aloe Vera',
                        'usage_instructions': 'Apply once or twice weekly. Leave on for 10-15 minutes.',
                        'price_range': '$15-25'
                    }
                ]
            },
            {
                'name': 'oiliness',
                'display_name': 'Oiliness',
                'description': 'Excess oil production occurs when sebaceous glands produce too much sebum, leading to shiny, greasy skin.',
                'severity': 'mild',
                'recommendations': [
                    {
                        'product_name': 'Oil Control Cleanser',
                        'product_type': 'Cleanser',
                        'description': 'Foaming cleanser that removes excess oil without over-drying.',
                        'ingredients': 'Charcoal, Tea Tree Oil, Glycerin',
                        'usage_instructions': 'Use morning and evening. Rinse thoroughly.',
                        'price_range': '$12-20'
                    },
                    {
                        'product_name': 'Oil-Free Gel Moisturizer',
                        'product_type': 'Moisturizer',
                        'description': 'Lightweight gel moisturizer for oil-prone skin.',
                        'ingredients': 'Niacinamide, Zinc, Mattifying Polymers',
                        'usage_instructions': 'Apply after cleansing and toning.',
                        'price_range': '$18-28'
                    }
                ]
            },
            {
                'name': 'redness',
                'display_name': 'Redness',
                'description': 'Facial redness can be caused by inflammation, sensitivity, rosacea, or irritation.',
                'severity': 'moderate',
                'recommendations': [
                    {
                        'product_name': 'Soothing Calming Mask',
                        'product_type': 'Face Mask',
                        'description': 'Reduces redness and soothes irritated skin.',
                        'ingredients': 'Chamomile, Aloe Vera, Centella Asiatica',
                        'usage_instructions': 'Apply 2-3 times weekly for 15 minutes.',
                        'price_range': '$20-32'
                    },
                    {
                        'product_name': 'Gentle Redness Reducer Serum',
                        'product_type': 'Serum',
                        'description': 'Calms inflammation and reduces redness.',
                        'ingredients': 'Niacinamide, Centella Asiatica, Aloe Vera',
                        'usage_instructions': 'Apply morning and evening to clean skin.',
                        'price_range': '$25-40'
                    }
                ]
            },
        ]

        # Create or update skin issues and recommendations
        for issue_data in issues_data:
            name = issue_data.pop('name')
            recommendations = issue_data.pop('recommendations')
            
            skin_issue, created = SkinIssue.objects.get_or_create(
                name=name,
                defaults=issue_data
            )
            
            status = "Created" if created else "Already exists"
            self.stdout.write(
                self.style.SUCCESS(f'{status}: {skin_issue.get_name_display()}')
            )
            
            # Add recommendations
            for rec_data in recommendations:
                recommendation, rec_created = SkincareRecommendation.objects.get_or_create(
                    skin_issue=skin_issue,
                    product_name=rec_data['product_name'],
                    defaults={
                        'product_type': rec_data['product_type'],
                        'description': rec_data['description'],
                        'ingredients': rec_data['ingredients'],
                        'usage_instructions': rec_data['usage_instructions'],
                        'price_range': rec_data['price_range'],
                    }
                )
                if rec_created:
                    self.stdout.write(
                        self.style.SUCCESS(f'  + Recommendation: {recommendation.product_name}')
                    )

        self.stdout.write(
            self.style.SUCCESS('Successfully populated skin issues and recommendations!')
        )
