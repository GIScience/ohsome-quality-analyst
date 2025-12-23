import pytest
from pydantic import ValidationError

from ohsome_quality_api.topics.models import Topic


def test_topic_filter_validation():
    with pytest.raises(ValidationError):
        Topic(
            aggregation_type=["area", "count", "length", "perimeter", "area/density"],
            filter="filter",
            indicators=["indicators"],
            source="source",
            ratio_filter="ratio_filter",
        )


def test_topic_filter_validation_geom_type():
    with pytest.raises(ValidationError):
        Topic(
            aggregation_type=["area", "count", "length", "perimeter", "area/density"],
            filter="building=yes",
            indicators=["indicators"],
            source="source",
            ratio_filter="ratio_filter",
        )


def test_topic_definition():
    Topic(
        key="key",
        name="name",
        description="description",
        indicators=["mapping-saturation"],
        aggregation_type="count",
        filter="building=yes and geometry:polygon",
    )
    Topic(
        key="key",
        name="name",
        description="description",
        indicators=["mapping-saturation"],
        aggregation_type="count",
        filter="building=yes and geometry:polygon",
        source="source",
    )
    Topic(
        key="key",
        name="name",
        description="description",
        indicators=["mapping-saturation"],
        aggregation_type="count",
        filter="type:way and highway=residential",
        source="source",
    )
    Topic(
        key="key",
        name="name",
        description="description",
        indicators=["mapping-saturation"],
        aggregation_type="count",
        filter="geometry:polygon and building=*",
        source="source",
    )
    Topic(
        key="key",
        name="name",
        description="description",
        indicators=[],
        aggregation_type="count",
        filter="geometry:polygon and building=*",
        source="source",
    )
    Topic(
        key="key",
        name="name",
        description="description",
        indicators=["mapping-saturation"],
        aggregation_type="count",
        filter="type:way and highway=residential",
        source="source",
        ratio_filter="ration_filter",
    )


def test_topic_definition_missing():
    with pytest.raises(ValidationError):
        Topic(key="key", name="name", description="description")


def test_topic_definition_extra():
    with pytest.raises(ValidationError):
        Topic(
            key="key",
            name="name",
            description="description",
            filter="filter",
            foo="bar",
        )
