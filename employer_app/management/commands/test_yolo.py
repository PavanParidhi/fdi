from django.core.management.base import BaseCommand
import os
from django.conf import settings

class Command(BaseCommand):
    help = 'Test YOLO model loading and basic functionality'

    def handle(self, *args, **options):
        self.stdout.write("Testing YOLO model...")
        
        try:
            # Check if YOLO model file exists
            yolo_path = os.path.join(settings.BASE_DIR, 'yolov5su.pt')
            if os.path.exists(yolo_path):
                self.stdout.write(self.style.SUCCESS(f"✓ YOLO model file found at: {yolo_path}"))
            else:
                self.stdout.write(self.style.WARNING(f"⚠ YOLO model file not found at: {yolo_path}"))
                return
            
            # Try to import and load YOLO
            try:
                from ultralytics import YOLO
                yolo_model = YOLO(yolo_path)
                self.stdout.write(self.style.SUCCESS("✓ YOLO model loaded successfully"))
                
                # Test basic prediction
                import numpy as np
                import cv2
                
                # Create a dummy image for testing
                dummy_image = np.zeros((640, 640, 3), dtype=np.uint8)
                results = yolo_model.predict(dummy_image, conf=0.5, imgsz=640, verbose=False)
                self.stdout.write(self.style.SUCCESS("✓ YOLO model prediction test passed"))
                
            except ImportError as e:
                self.stdout.write(self.style.ERROR(f"✗ Failed to import ultralytics: {e}"))
                self.stdout.write("Please install ultralytics: pip install ultralytics")
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"✗ Failed to load YOLO model: {e}"))
                
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"✗ Error during testing: {e}"))
        
        self.stdout.write("YOLO test completed.")
