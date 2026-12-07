import pyrealsense2 as rs
import numpy as np
import cv2
import supervision as sv
#import base64
from inference import get_model
# from inference_sdk import InferenceHTTPClient, InferenceConfiguration
# from pycocotools import mask as mask_utils
def __init__(self):
    print("Importing libraries...")
    model = get_model(api_key="ldmLj7uCGUiHZxVAwPWF")
    self.mask_annotator = sv.MaskAnnotator()
    self.label_annotator = sv.LabelAnnotator()


# # 1. Connect to Roboflow
# client = InferenceHTTPClient(
#     api_url="https://serverless.roboflow.com",
#     api_key="ldmLj7uCGUiHZxVAwPWF"
# ).configure(
#     InferenceConfiguration(
#         api_key_transport="header"
#     )
# )



def edge_detect(img):

    print("start detect")

    prediction = self.model.infer(
        img,
        confidence=0.4
    )[0]
    detections = sv.Detections.from_inference(prediction)
    annotated_image = self.mask_annotator.annotate(
        scene=img.copy(),
        detections=detections
    )
    # Draw labels over masks
    annotated_image = self.label_annotator.annotate(
        scene=annotated_image,
        detections=detections,
        labels=labels
    )
    cv2.imshow("Filtered Segmentation", annotated_image)
    cv2.waitKey(1)
        

    # # 2. Convert RealSense image to JPEG
    # success, buffer = cv2.imencode(".jpg", img)

    # if not success:
    #     print("Could not encode image")
    #     return None

    # # 3. Convert JPEG to base64
    # image_base64 = base64.b64encode(buffer).decode("utf-8")

    # # 4. Send image to Roboflow workflow
    # result = client.run_workflow(
    # workspace_name="chloes-workspace-rduk3",
    # workflow_id="general-segmentation-api",
    # images={
    #     "image": image_base64
    # },
    # parameters={
    #     "classes": "sidewalk"
    # },
    # use_cache=True
    # )

    # print("Roboflow prediction complete")

    # # 5. Access predictions
    # predictions = result[0]["predictions"]["predictions"]

    # if len(predictions) == 0:
    #     print("No sidewalk detected")
    #     return None

    # # 6. Extract segmentation mask
    # rle = predictions[0]["rle_mask"].copy()

    # # Convert RLE counts to bytes
    # rle["counts"] = rle["counts"].encode("utf-8")

    # # Decode mask into NumPy array
    # mask = mask_utils.decode(rle)

    # print("Mask shape:", mask.shape)

    # # 7. Convert mask to OpenCV format
    # mask_uint8 = (mask * 255).astype(np.uint8)

    # # Resize mask if dimensions differ from camera image
    # if mask_uint8.shape[:2] != img.shape[:2]:
    #     mask_uint8 = cv2.resize(
    #         mask_uint8,
    #         (img.shape[1], img.shape[0]),
    #         interpolation=cv2.INTER_NEAREST
    #     )

    # # 8. Find sidewalk boundaries
    # contours, hierarchy = cv2.findContours(
    #     mask_uint8,
    #     cv2.RETR_EXTERNAL,
    #     cv2.CHAIN_APPROX_SIMPLE
    # )

    # # 9. Draw boundaries on original image
    # output = img.copy()

    # cv2.drawContours(
    #     output,
    #     contours,
    #     -1,
    #     (0, 255, 0),
    #     2
    # )

    # # 10. Display results (for testing only)
    # cv2.imshow("Sidewalk Edges", output)
    # cv2.imshow("Segmentation Mask", mask_uint8)

    # cv2.waitKey(1)

    # # 11. Return results
    # return mask, contours
