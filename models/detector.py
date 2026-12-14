from imageai.Detection import ObjectDetection
def detect_objects_on_road(image, output_image, model_path):
    detector = ObjectDetection()
    model_path = model_path
    detector.setModelTypeAsYOLOv3()
    detector.setModelPath(model_path)
    detector.loadModel()

    detections = detector.detectObjectsFromImage(
    input_image=image,
    output_image_path=output_image,
    minimum_percentage_probability=30)
    return detections