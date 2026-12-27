from typing import Literal
from pydantic import BaseModel, Field


class BoundingBox(BaseModel):
    x_min: int = Field(ge=0, le=1000)
    y_min: int = Field(ge=0, le=1000)
    x_max: int = Field(ge=0, le=1000)
    y_max: int = Field(ge=0, le=1000)


class DetectedObject(BaseModel):
    label: str
    confidence: float = Field(ge=0, le=1)
    bounding_box: BoundingBox
    color: str
    size: Literal["small", "medium", "large"]
    position: Literal["left", "center", "right"]

    def __repr__(self):
        return (
            f"{self.__class__.__name__}("
            f"label={self.label}, "
            f"confidence={self.confidence})"
        )

    def to_dict(self):
        return self.model_dump()


# Dynamically generated subclasses
OBJECT_CLASSES = {}


def create_object_subclass(label: str):

    class_name = "".join(
        word.capitalize()
        for word in label.replace("-", " ").split()
        if word.isalnum()
    )

    if not class_name:
        class_name = "UnknownObject"

    if class_name not in OBJECT_CLASSES:

        OBJECT_CLASSES[class_name] = type(
            class_name,
            (DetectedObject,),
            {"__module__": __name__}
        )

    return OBJECT_CLASSES[class_name]


def create_object_instance(data: dict):

    object_class = create_object_subclass(data["label"])

    return object_class(**data)


class ImageAnalysisResult(BaseModel):
    objects: list[DetectedObject] = Field(
        min_length=3,
        max_length=3
    )