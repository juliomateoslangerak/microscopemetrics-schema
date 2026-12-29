from __future__ import annotations

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal
from enum import Enum
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    SerializationInfo,
    SerializerFunctionWrapHandler,
    field_validator,
    model_serializer
)


metamodel_version = "1.11.0"
version = "None"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        serialize_by_alias = True,
        validate_by_name = True,
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )





class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'microscopemetrics_schema',
     'default_range': 'string',
     'description': 'A schema for microscope-metrics, a python package for '
                    'microscope QC',
     'id': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema',
     'imports': ['linkml:types',
                 'core',
                 'measurements',
                 'analyses/field_illumination',
                 'analyses/psf_beads',
                 'analyses/coregistration',
                 'analyses/light_source_power',
                 'analyses/stage_drift',
                 'analyses/user_experiment',
                 'samples/homogeneous_field',
                 'samples/beads',
                 'samples/light_source_power',
                 'samples/user_sample'],
     'license': 'GNU GPL v3.0',
     'name': 'microscopemetrics-schema',
     'prefixes': {'example': {'prefix_prefix': 'example',
                              'prefix_reference': 'http://www.example.org/rdf#'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'microscopemetrics_schema': {'prefix_prefix': 'microscopemetrics_schema',
                                               'prefix_reference': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/'}},
     'see_also': ['https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema'],
     'source_file': 'src/microscopemetrics_schema/schema/microscopemetrics_schema.yaml',
     'title': 'microscopemetrics-schema'} )

class CommentTypesEnum(str, Enum):
    """
    The type of the comment
    """
    acuisition = "acuisition"
    """
    The comment is referring to the acquisition
    """
    processing = "processing"
    """
    The comment is referring to the processing
    """
    other = "other"
    """
    The comment is referring to something else
    """


class DomainEnum(str, Enum):
    """
    Enum describing the physical domain of the measurement
    """
    space = "space"
    """
    The physical space
    """
    time = "time"
    """
    The temporal domain
    """
    intensity = "intensity"
    """
    The light intensity domain
    """


class DimensionEnum(str, Enum):
    """
    Possible axis of measurement
    """
    x_axis = "x_axis"
    """
    The X axis
    """
    y_axis = "y_axis"
    """
    The Y axis
    """
    z_axis = "z_axis"
    """
    The Z axis
    """
    channel = "channel"
    """
    The C axis
    """
    time = "time"
    """
    The T axis
    """
    xy_plane = "xy_plane"
    """
    The XY plane
    """
    xz_plane = "xz_plane"
    """
    The XZ plane
    """
    yz_plane = "yz_plane"
    """
    The YZ plane
    """


class AggregationMethodEnum(str, Enum):
    """
    Methods for data aggregation
    """
    mean = "mean"
    """
    The mean value
    """
    median = "median"
    """
    The median value
    """
    ratio = "ratio"
    """
    The ratio value
    """
    sum = "sum"
    """
    The sum value
    """
    max = "max"
    """
    The maximum value
    """
    min = "min"
    """
    The minimum value
    """
    std = "std"
    """
    The standard deviation of the mean
    """


class MeasuringLocationEnum(str, Enum):
    """
    The location at which the measurement was taken.
    """
    source_exit = "source_exit"
    """
    Power at the exit of the light source
    """
    fiber_exit = "fiber_exit"
    """
    Power at the exit of the fiber
    """
    objective_backfocal = "objective_backfocal"
    """
    Power at the back focal plane of the objective
    """
    objective_exit = "objective_exit"
    """
    Power at the exit of the objective
    """
    objective_focal = "objective_focal"
    """
    Power at the focal plane of the objective
    """
    other = "other"
    """
    Other location
    """


class PlaneAxisEnum(str, Enum):
    """
    The axis of the plane
    """
    xy_plane = "xy_plane"
    """
    The XY plane
    """
    xz_plane = "xz_plane"
    """
    The XZ plane
    """
    yz_plane = "yz_plane"
    """
    The YZ plane
    """


class MicroscopeTypeEnum(str, Enum):
    """
    The type of the microscope
    """
    widefield = "widefield"
    """
    A wide-field microscope
    """
    confocal = "confocal"
    """
    A confocal microscope
    """
    sted = "sted"
    """
    A STED microscope
    """
    sim_3d = "sim_3d"
    """
    A 3D-SIM microscope
    """
    other = "other"
    """
    Another type of microscope
    """


class OMEROObjectTypeEnum(str, Enum):
    """
    The type of the OMERO object
    """
    image = "image"
    """
    An image
    """
    channel = "channel"
    """
    A channel
    """
    dataset = "dataset"
    """
    A dataset
    """
    project = "project"
    """
    A project
    """
    experimentergroup = "experimentergroup"
    """
    A group
    """
    experimenter = "experimenter"
    """
    An experimenter
    """
    table = "table"
    """
    A table
    """
    key_values = "key_values"
    """
    A set of key-value pairs
    """
    tag = "tag"
    """
    A tag
    """
    comment = "comment"
    """
    A comment
    """
    roi = "roi"
    """
    A region of interest
    """
    fileannotation = "fileannotation"
    """
    A file
    """



class HasSampleMixin(ConfiguredBaseModel):
    """
    A mixin for objects that have a sample.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'mixin': True})

    sample: Optional[Sample] = Field(default=None, description="""The physical sample that was imaged""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasSampleMixin']} })


class HasInputParametersMixin(ConfiguredBaseModel):
    """
    A mixin for objects that have input parameters.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'mixin': True})

    input_parameters: Optional[Any] = Field(default=None, description="""The input parameters for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasInputParametersMixin']} })


class MetricsInputData(ConfiguredBaseModel):
    """
    An abstract class for analysis input data
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core'})

    pass


class MetricsInputParameters(ConfiguredBaseModel):
    """
    An abstract class for analysis inputs parameters
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core'})

    pass


class MetricsOutput(ConfiguredBaseModel):
    """
    An abstract class for analysis outputs
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core'})

    processing_application: list[str] = Field(default=..., description="""The application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_version: list[str] = Field(default=..., description="""The version of the application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_entity: Optional[list[str]] = Field(default=None, description="""The entity that processed the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_datetime: datetime  = Field(default=..., description="""The datetime of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_log: Optional[str] = Field(default=None, description="""The log of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    warnings: Optional[list[str]] = Field(default=None, description="""The warnings of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    errors: Optional[list[str]] = Field(default=None, description="""The errors of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    validated: bool = Field(default=False, description="""Has the dataset been validated by a human""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput'], 'ifabsent': 'bool(false)'} })
    validation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    measurements: Optional[list[MeasurementsSeries]] = Field(default=None, description="""The measurement results of the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })
    comment: Optional[Comment] = Field(default=None, description="""A human readable comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })


class CentersOfMass(ConfiguredBaseModel):
    """
    The center of mass of detected objects. Intended to be used with ROIs.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'mixin': True})

    pass


class CentersGeometric(ConfiguredBaseModel):
    """
    The geometric center of detected objects. Intended to be used with ROIs.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'mixin': True})

    pass


class CentersFitted(ConfiguredBaseModel):
    """
    The fitted center of detected objects. Intended to be used with ROIs.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'mixin': True})

    pass


class CentersMaxIntensity(ConfiguredBaseModel):
    """
    The position of maximum intensity of detected objects. Intended to be used with ROIs.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'mixin': True})

    pass


class ProfilesIntensity(ConfiguredBaseModel):
    """
    Profiles computed on the image. Intended to be used with ROIs.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'mixin': True})

    intensity_profiles_table: Optional[Table] = Field(default=None, description="""Linked table of profiles""", json_schema_extra = { "linkml_meta": {'domain_of': ['ProfilesIntensity']} })


class RoiMeasurements(ConfiguredBaseModel):
    """
    Measurements computed on the ROIs of an image. Intended to be used with ROIs.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'mixin': True})

    measurements_table: Optional[Table] = Field(default=None, description="""Linked table of measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['RoiMeasurements']} })


class MeasurementsSeries(ConfiguredBaseModel):
    """
    A series of Measurements sharing the same conditional origin
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements'})

    measurements: list[Measurement] = Field(default=..., description="""A series of Measurements sharing the same conditional origin""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })


class Measurement(ConfiguredBaseModel):
    """
    A derived measurement taken in a metrics dataset
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TotalBeadCount(Measurement):
    """
    Total number of beads detected in the measurement series.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Total Bead Count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredValidCount(Measurement):
    """
    Number of beads analyzed in the measurement series.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered Valid Count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredLateralEdgeCount(Measurement):
    """
    Number of beads considered for being too close to the edge of the image in the measurement series.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered Lateral Edge Count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredSelfProximityCount(Measurement):
    """
    Number of beads considered for being too close to another bead in the measurement series.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered Self Proximity Count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredAxialEdgeCount(Measurement):
    """
    Number of beads considered as being too close to the top and or bottom of the image. These beads are not considered for the z axis FWHM measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered Axial Edge Count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredOutlierCount(Measurement):
    """
    Number of beads considered as outliers in the measurement series.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered Outlier Count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class HasImage(ConfiguredBaseModel):
    """
    Mixin for measurements that are associated with an image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'mixin': True})

    image_name: Optional[str] = Field(default=None, description="""The name of the image where the measurement was taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasImage']} })
    image_id: Optional[str] = Field(default=None, description="""The id of the image where the measurement was taken. If images are originary in OMERO this is the image_id.""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasImage']} })


class HasChannel(ConfiguredBaseModel):
    """
    Mixin for measurements that are associated with a channel
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'mixin': True})

    channel_name: str = Field(default=..., description="""Name of the channel""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    channel_nr: int = Field(default=..., description="""Number of the channel. The position it occupies in the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel', 'StageDriftInputParameters']} })
    ex_wavelength: Optional[int] = Field(default=None, description="""The excitation wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    em_wavelength: Optional[int] = Field(default=None, description="""The emission wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })


class HasMeasuringInstrument(ConfiguredBaseModel):
    """
    Mixin for measurements that are associated with a measuring instrument
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'mixin': True})

    measuring_instrument: Instrument = Field(default=..., description="""Instrument used to take the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasMeasuringInstrument']} })


class HasMeasuredDevice(ConfiguredBaseModel):
    """
    Mixin for measurements that are associated with a measured device
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/measurements',
         'mixin': True})

    measured_device: Device = Field(default=..., description="""Device measured by measurement_device""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasMeasuredDevice']} })


class FieldIlluminationInputData(MetricsInputData):
    """
    Input data for field illumination analysis
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination'})

    field_illumination_images: list[Image] = Field(default=..., description="""Input parameter: homogeneity image provided in the order TZYXC. While the analysis accepts multiple channels, the T and Z dimensions are expected to be 1.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputData']} })


class FieldIlluminationInputParameters(MetricsInputParameters):
    """
    Input parameters for field illumination analysis
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'saturation_threshold': {'name': 'saturation_threshold',
                                                 'required': True}}})

    bit_depth: Optional[int] = Field(default=None, description="""Detector bit depth""", ge=1, le=64, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters']} })
    saturation_threshold: float = Field(default=0.01, description="""Tolerated saturation threshold. If the amount of saturated pixels is above this threshold, the image is considered as saturated and the analysis is not performed.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters'],
         'ifabsent': 'float(0.01)'} })
    corner_fraction: float = Field(default=0.1, description="""Input parameter: the proportion of the image to be considered as corner or center""", ge=0.01, le=0.49, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters'], 'ifabsent': 'float(0.1)'} })
    sigma: float = Field(default=5.0, description="""Input parameter: the sigma for the smoothing gaussian filter to be applied prior to analysis""", ge=2.0, le=8.0, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters'], 'ifabsent': 'float(5.0)'} })


class FieldIlluminationOutput(MetricsOutput):
    """
    Output data for field illumination analysis
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'intensity_profiles': {'description': 'Intensity profiles for '
                                                              'the field illumination '
                                                              'analysis in the '
                                                              'different directions',
                                               'name': 'intensity_profiles'}}})

    intensity_profiles: Optional[list[Table]] = Field(default=None, description="""Intensity profiles for the field illumination analysis in the different directions""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationOutput', 'UserExperimentOutput']} })
    roi_profiles: Optional[list[Roi]] = Field(default=None, description="""line ROIs used to compute the intensity profiles""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationOutput']} })
    roi_corners: Optional[list[Roi]] = Field(default=None, description="""Rectangular ROIs used to compute the corner intensities. The sama ROI is assigned to multiple images.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationOutput']} })
    roi_centers_of_mass: Optional[list[Roi]] = Field(default=None, description="""Point ROIs marking the center of mass of the area of maximum illumination. When the image is very flat, the 99 percentile is used instead. One point per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationOutput']} })
    roi_centers_geometric: Optional[list[Roi]] = Field(default=None, description="""Point ROIs marking the geometric center of the area of maximum illumination. One point per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationOutput']} })
    roi_centers_fitted: Optional[list[Roi]] = Field(default=None, description="""Point ROIs marking the fitted center of the area of maximum illumination. One point per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationOutput']} })
    roi_centers_max_intensity: Optional[list[Roi]] = Field(default=None, description="""Point ROIs marking the maximum intensity of the area of maximum illumination. One point per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationOutput']} })
    roi_center_region: Optional[list[Roi]] = Field(default=None, description="""Mask ROIs marking the area of maximum illumination. One mask per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationOutput']} })
    processing_application: list[str] = Field(default=..., description="""The application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_version: list[str] = Field(default=..., description="""The version of the application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_entity: Optional[list[str]] = Field(default=None, description="""The entity that processed the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_datetime: datetime  = Field(default=..., description="""The datetime of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_log: Optional[str] = Field(default=None, description="""The log of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    warnings: Optional[list[str]] = Field(default=None, description="""The warnings of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    errors: Optional[list[str]] = Field(default=None, description="""The errors of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    validated: bool = Field(default=False, description="""Has the dataset been validated by a human""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput'], 'ifabsent': 'bool(false)'} })
    validation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    measurements: Optional[list[MeasurementsSeries]] = Field(default=None, description="""The measurement results of the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })
    comment: Optional[Comment] = Field(default=None, description="""A human readable comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })


class FieldIlluminationMeasurements(HasChannel, MeasurementsSeries):
    """
    Measurement results for field illumination analysis related to the channel
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'mixins': ['HasChannel']})

    channel_name: str = Field(default=..., description="""Name of the channel""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    channel_nr: int = Field(default=..., description="""Number of the channel. The position it occupies in the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel', 'StageDriftInputParameters']} })
    ex_wavelength: Optional[int] = Field(default=None, description="""The excitation wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    em_wavelength: Optional[int] = Field(default=None, description="""The emission wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    measurements: list[Measurement] = Field(default=..., description="""A series of Measurements sharing the same conditional origin""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })


class CenterRegionIntensityFraction(Measurement):
    """
    The fraction of the upper intensity range occupied by the center of illumination region. That is, a value of 0.1 means that the center of illumination occupies the top 10% of the intensity range. microscope-metrics tries to adapt the threshold of this intensity so that the area occupied is not too large. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': 0.0,
                                  'name': 'value'}},
         'title': 'Center Region Intensity Fraction'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterRegionAreaFraction(Measurement):
    """
    The fraction of the area occupied by the center of illumination region. If the centre upper intensity fraction is 0.1, that means that the center of illumination occupies 10% of the area of the image. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': 0.0,
                                  'name': 'value'}},
         'title': 'Center Region Area Fraction'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterOfMassY(Measurement):
    """
    The y coordinate of the center of mass of the center of illumination region. In pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Center of Mass Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterOfMassYRelative(Measurement):
    """
    The relative y position of the center of mass of the center of illumination region. Relative to the image size along that axis. -1.0 is upper edge, 0.0 is center and 1.0 is lower edge. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Center of Mass Y Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterOfMassX(Measurement):
    """
    The x coordinate of the center of mass of the center of illumination region. In pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Center of Mass X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterOfMassXRelative(Measurement):
    """
    The relative x position of the center of mass of the center of illumination region. Relative to the image size along that axis. -1.0 is left edge, 0.0 is center and 1.0 is right edge. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Center of Mass X Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterOfMassDistanceRelative(Measurement):
    """
    The relative distance of the centers of mass to the center of the image. Relative to the distance to an image edge. 1.0 is centered, 0.0 is at the lateral edge. Negative values when center is towards the corner of the image.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Center of Mass Distance Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterGeometricY(Measurement):
    """
    The y coordinate of the geometric center of the center of illumination region. In pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Center Geometric Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterGeometricYRelative(Measurement):
    """
    The relative y position of the geometric center of the center of illumination region. Relative to the image size along that axis. -1.0 is upper edge, 0.0 is center and 1.0 is lower edge. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Center Geometric Y Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterGeometricX(Measurement):
    """
    The x coordinate of the geometric center of the center of illumination region. In pixels
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Center Geometric X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterGeometricXRelative(Measurement):
    """
    The relative x position of the geometric center of the center of illumination region. Relative to the image size along that axis. -1.0 is left edge, 0.0 is center and 1.0 is right edge.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Center Geometric X Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterGeometricDistanceRelative(Measurement):
    """
    The relative distance of the geometric center to the center of the image. Relative to the distance to an image edge. 1.0 is centered, 0.0 is at the lateral edge. Negative values when center is towards the corner of the image.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Center Geometric Distance Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterFittedY(Measurement):
    """
    The y coordinate of the fitted center of illumination. In pixels
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Center Fitted Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterFittedYRelative(Measurement):
    """
    The relative y position of the fitted center of illumination. Relative to the image size along that axis. -1.0 is upper edge, 0.0 is center and 1.0 is lower edge.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Center Fitted Y Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterFittedX(Measurement):
    """
    The x coordinate of the fitted center of illumination. In pixels
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Center Fitted X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterFittedXRelative(Measurement):
    """
    The relative x position of the fitted center of illumination. Relative to the image size along that axis. -1.0 is left edge, 0.0 is center and 1.0 is right edge.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Center Fitted X Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CenterFittedDistanceRelative(Measurement):
    """
    The relative distance of the fitted center of illumination to the center of the image. Relative to the distance to an image edge. 1.0 is centered, 0.0 is at the lateral edge. Negative values when center is towards the corner of the image.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Center Fitted Distance Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MaxIntensity(Measurement):
    """
    The maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Max Intensity'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MaxMinIntensityRatio(Measurement):
    """
    The intensity ratio between the maximum and minimum intensity (min_int/max_int).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': 0.0,
                                  'name': 'value'}},
         'title': 'Max Min Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MeanCornerIntensityRatio(Measurement):
    """
    The intensity ratio between the center of illumination and the mean of all four corners.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': 0.0,
                                  'name': 'value'}},
         'title': 'Mean Corner Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MinCornerIntensityRatio(Measurement):
    """
    The intensity ratio between the center of illumination and the lowest intensity corner.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': 0.0,
                                  'name': 'value'}},
         'title': 'Min Corner Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MaxIntensityPosY(Measurement):
    """
    The y coordinate of the maximum intensity of the center of illumination. In pixels
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Max Intensity Pos Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MaxIntensityPosYRelative(Measurement):
    """
    The relative y position of the maximum intensity of the center of illumination. Relative to the image size along that axis. -1.0 is upper edge, 0.0 is center and 1.0 is lower edge.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Max Intensity Pos Y Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MaxIntensityPosX(Measurement):
    """
    The x coordinate of the maximum intensity of the center of illumination. In pixels
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Max Intensity Pos X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MaxIntensityPosXRelative(Measurement):
    """
    The relative x position of the maximum intensity of the center of illumination. Relative to the image size along that axis. -1.0 is left edge, 0.0 is center and 1.0 is right edge.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Max Intensity Pos X Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MaxIntensityDistanceRelative(Measurement):
    """
    The relative distance of the maximum intensity to the center of the image. Relative to the distance to an image edge. 1.0 is centered, 0.0 is at the lateral edge. Negative values when center is towards the corner of the image.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'slot_usage': {'value': {'maximum_value': 1.0,
                                  'minimum_value': -1.0,
                                  'name': 'value'}},
         'title': 'Max Intensity Distance Relative'})

    value: float = Field(default=..., description="""The literal value of the measurement""", ge=-1.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TopLeftIntensityMean(Measurement):
    """
    The mean intensity of the top-left corner of the image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Top Left Intensity Mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TopLeftIntensityRatio(Measurement):
    """
    The mean intensity of the top-left corner of the image divided by the maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Top Left Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TopCenterIntensityMean(Measurement):
    """
    The mean intensity of the top-center of the image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Top Center Intensity Mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TopCenterIntensityRatio(Measurement):
    """
    The mean intensity of the top-center of the image divided by the maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Top Center Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TopRightIntensityMean(Measurement):
    """
    The mean intensity of the top-right corner of the image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Top Right Intensity Mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TopRightIntensityRatio(Measurement):
    """
    The mean intensity of the top-right corner of the image divided by the maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Top Right Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MiddleLeftIntensityMean(Measurement):
    """
    The mean intensity of the middle-left of the image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Middle Left Intensity Mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MiddleLeftIntensityRatio(Measurement):
    """
    The mean intensity of the middle-left of the image divided by the maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Middle Left Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MiddleCenterIntensityMean(Measurement):
    """
    The mean intensity of the middle-center of the image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Middle Center Intensity Mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MiddleCenterIntensityRatio(Measurement):
    """
    The mean intensity of the middle-center of the image divided by the maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Middle Center Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MiddleRightIntensityMean(Measurement):
    """
    The mean intensity of the middle-right of the image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Middle Right Intensity Mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MiddleRightIntensityRatio(Measurement):
    """
    The mean intensity of the middle-right of the image divided by the maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Middle Right Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class BottomLeftIntensityMean(Measurement):
    """
    The mean intensity of the bottom-left of the image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Bottom Left Intensity Mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class BottomLeftIntensityRatio(Measurement):
    """
    The mean intensity of the bottom-left of the image divided by the maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Bottom Left Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class BottomCenterIntensityMean(Measurement):
    """
    The mean intensity of the bottom-center of the image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Bottom Center Intensity Mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class BottomCenterIntensityRatio(Measurement):
    """
    The mean intensity of the bottom-center of the image divided by the maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Bottom Center Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class BottomRightIntensityMean(Measurement):
    """
    The mean intensity of the bottom-right of the image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Bottom Right Intensity Mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class BottomRightIntensityRatio(Measurement):
    """
    The mean intensity of the bottom-right of the image divided by the maximum intensity of the center of illumination
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'title': 'Bottom Right Intensity Ratio'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PSFBeadsInputData(MetricsInputData):
    """
    A PSF beads input data
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads'})

    psf_beads_images: list[Image] = Field(default=..., description="""The image containing the beads provided in the order TZYXC. More than one image can be provided if the image conditions are the same.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputData']} })


class PSFBeadsInputParameters(MetricsInputParameters):
    """
    A PSF beads input parameters
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads'})

    bit_depth: Optional[int] = Field(default=None, description="""Detector bit depth""", ge=1, le=64, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters']} })
    saturation_threshold: Optional[float] = Field(default=0.01, description="""Tolerated saturation threshold. If the amount of saturated pixels is above this threshold, the image is considered as saturated and the analysis is not performed.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters'],
         'ifabsent': 'float(0.01)'} })
    min_lateral_distance_px: float = Field(default=20, description="""Minimal distance that has to separate laterally the beads represented in pixels. This distance is also used to calculate the minimal distance to the edge of the image.""", ge=10.0, le=100.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(20)'} })
    min_axial_distance_px: float = Field(default=20, description="""Minimal distance that has to separate axially the beads represented in pixels. This distance is also used to calculate the minimal distance to the edge of the image.""", ge=10.0, le=100.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(20)'} })
    sigma_min: float = Field(default=1.0, description="""Min value for the range of sigmas used in for the detection of the beads. Lower values will tend to include noisy pixels as beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(1.0)'} })
    sigma_max: float = Field(default=5.0, description="""Max value for the range of sigmas used in for the detection of the beads. Higher values will tend to detect larger objects as beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(5.0)'} })
    snr_threshold: float = Field(default=10.0, description="""Signal to noise ratio threshold to be used for bead detection.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters'],
         'ifabsent': 'float(10.0)'} })
    fitting_gaussian_r2_threshold: float = Field(default=0.95, description="""Threshold for the coefficient of determination (R^2) of the gaussian fit to be considered good.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(0.95)'} })
    fitting_airy_r2_threshold: float = Field(default=0.5, description="""Threshold for the coefficient of determination (R^2) of the airy fit to be considered good.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters'], 'ifabsent': 'float(0.5)'} })
    intensity_robust_z_score_threshold: float = Field(default=2.0, description="""Threshold for the robust z-score of the intensity of the bead to be considered good.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters'], 'ifabsent': 'float(2.0)'} })


class PSFBeadsOutput(MetricsOutput):
    """
    Output of the PSF beads analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads'})

    analyzed_bead_centers: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads that have been analyzed. One point shape will be provided per bead correctly detected. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    considered_bead_centers_lateral_edge: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as too close to the edge of the image. Measurements on these bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    considered_bead_centers_self_proximity: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as too close to another bead. Measurements on these bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    considered_bead_centers_axial_edge: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as too close to the top and or bottom of the image. Measurements on these bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    considered_bead_centers_outlier: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as being outliers. Intensity robust z-score over requested threshold. Measurements on these bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    bead_properties: Optional[Table] = Field(default=None, description="""Properties associated with the analysis of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    considered_bead_centers_z_fit_airy_quality: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as the airy fit quality in z was not good enough. coefficient of determination (R^2) (R^2) over requested threshold. Measurements in z for this bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    considered_bead_centers_y_fit_airy_quality: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as the airy fit quality in y was not good enough. coefficient of determination (R^2) (R^2) over requested threshold. Measurements in y for this bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    considered_bead_centers_x_fit_airy_quality: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as the airy fit quality in x was not good enough. coefficient of determination (R^2) (R^2) over requested threshold. Measurements in x for this bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    considered_bead_centers_z_fit_gaussian_quality: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as the gaussian fit quality in z was not good enough. coefficient of determination (R^2) (R^2) over requested threshold. Measurements in z for this bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    considered_bead_centers_y_fit_gaussian_quality: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as the gaussian fit quality in y was not good enough. coefficient of determination (R^2) (R^2) over requested threshold. Measurements in y for this bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    considered_bead_centers_x_fit_gaussian_quality: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as the airy gaussian quality in x was not good enough. coefficient of determination (R^2) (R^2) over requested threshold. Measurements in x for this bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    bead_profiles_z: Optional[Table] = Field(default=None, description="""The intensity profiles along the z axis of the analyzed beads as well as the fits.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    bead_profiles_y: Optional[Table] = Field(default=None, description="""The intensity profiles along the y axis of the analyzed beads as well as the fits.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    bead_profiles_x: Optional[Table] = Field(default=None, description="""The intensity profiles along the x axis of the analyzed beads as well as the fits.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    average_bead: Optional[Image] = Field(default=None, description="""The average bead image created from all the beads considered valid. The average bead is calculated after aligning the beads in all three axes. This one image contains all the channels. If the analysis does not detect at least two beads in a channel, the average bead for this channel is not calculated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput']} })
    processing_application: list[str] = Field(default=..., description="""The application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_version: list[str] = Field(default=..., description="""The version of the application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_entity: Optional[list[str]] = Field(default=None, description="""The entity that processed the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_datetime: datetime  = Field(default=..., description="""The datetime of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_log: Optional[str] = Field(default=None, description="""The log of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    warnings: Optional[list[str]] = Field(default=None, description="""The warnings of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    errors: Optional[list[str]] = Field(default=None, description="""The errors of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    validated: bool = Field(default=False, description="""Has the dataset been validated by a human""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput'], 'ifabsent': 'bool(false)'} })
    validation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    measurements: Optional[list[MeasurementsSeries]] = Field(default=None, description="""The measurement results of the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })
    comment: Optional[Comment] = Field(default=None, description="""A human readable comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })


class PSFBeadsMeasurement(HasChannel, MeasurementsSeries):
    """
    PSF beads measurement results related to teh channel
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'mixins': ['HasChannel']})

    channel_name: str = Field(default=..., description="""Name of the channel""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    channel_nr: int = Field(default=..., description="""Number of the channel. The position it occupies in the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel', 'StageDriftInputParameters']} })
    ex_wavelength: Optional[int] = Field(default=None, description="""The excitation wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    em_wavelength: Optional[int] = Field(default=None, description="""The emission wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    measurements: list[Measurement] = Field(default=..., description="""A series of Measurements sharing the same conditional origin""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })


class ConsideredIntensityStdOutlierCount(Measurement):
    """
    Number of beads considered as being too intense and potentially represent a cluster of beads. These beads have a robust z-score over the requested threshold for the standard deviation of the intensity. Measurements on these beads are not averaged into the measurements. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered intensity std outlier count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredBadFitAiryZCount(Measurement):
    """
    Number of beads considered as having a bad airy fit quality in the z axis. The fitting measurements are not averaged into the measurements. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered bad fit airy Z count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredBadFitAiryYCount(Measurement):
    """
    Number of beads considered as having a bad airy fit quality in the y axis. The fitting measurements are not averaged into the measurements. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered bad fit airy Y count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredBadFitAiryXCount(Measurement):
    """
    Number of beads considered as having a bad airy fit quality in the x axis. The fitting measurements are not averaged into the measurements. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered bad fit airy X count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredBadFitGaussianZCount(Measurement):
    """
    Number of beads considered as having a bad gaussian fit quality in the z axis. The fitting measurements are not averaged into the measurements. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered bad fit gaussian Z count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredBadFitGaussianYCount(Measurement):
    """
    Number of beads considered as having a bad gaussian fit quality in the y axis. The fitting measurements are not averaged into the measurements. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered bad fit gaussian Y count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ConsideredBadFitGaussianXCount(Measurement):
    """
    Number of beads considered as having a bad gaussian fit quality in the x axis. The fitting measurements are not averaged into the measurements. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Considered bad fit gaussian X count'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class IntensityIntegratedMean(Measurement):
    """
    Mean integrated intensity of the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Intensity integrated mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class IntensityIntegratedMedian(Measurement):
    """
    Median integrated intensity of the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Intensity integrated median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class IntensityMaxMean(Measurement):
    """
    Mean maximum intensity of the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Intensity max mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class IntensityMaxMedian(Measurement):
    """
    Median maximum intensity of the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Intensity max median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class IntensityMinMean(Measurement):
    """
    Mean minimum intensity of the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Intensity min mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class IntensityMinMedian(Measurement):
    """
    Median minimum intensity of the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Intensity min median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class IntensityStdMean(Measurement):
    """
    Mean standard deviation of the intensity of the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Intensity std mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class IntensityStdMedian(Measurement):
    """
    Median standard deviation of the intensity of the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Intensity std median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitAiryR2ZMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the airy fit in the z axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit airy R2 Z mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitAiryR2ZMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the airy fit in the z axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit airy R2 Z median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitAiryR2YMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the airy fit in the y axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit airy R2 Y mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitAiryR2YMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the airy fit in the y axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit airy R2 Y median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitAiryR2XMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the airy fit in the x axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit airy R2 X mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitAiryR2XMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the airy fit in the x axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit airy R2 X median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitGaussianR2ZMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the gaussian fit in the z axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit gaussian R2 Z mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitGaussianR2ZMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the gaussian fit in the z axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit gaussian R2 Z median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitGaussianR2YMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the gaussian fit in the y axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit gaussian R2 Y mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitGaussianR2YMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the gaussian fit in the y axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit gaussian R2 Y median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitGaussianR2XMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the gaussian fit in the x axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit gaussian R2 X mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FitGaussianR2XMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the gaussian fit in the x axis for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'Fit gaussian R2 X median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmPixelZMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the Z axis in pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM pixel Z mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmPixelZMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the Z axis in pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM pixel Z median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmPixelYMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the Y axis in pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM pixel Y mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmPixelYMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the Y axis in pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM pixel Y median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmPixelXMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the X axis in pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM pixel X mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmPixelXMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the X axis in pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM pixel X median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmMicronZMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the Z axis in microns. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM micron Z mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmMicronZMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the Z axis in microns. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM micron Z median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmMicronYMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the Y axis in microns. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM micron Y mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmMicronYMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the Y axis in microns. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM micron Y median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmMicronXMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the X axis in microns. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM micron X mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmMicronXMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the X axis in microns. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM micron X median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmLateralAsymmetryRatioMean(Measurement):
    """
    Mean lateral FWHM asymmetry ratio for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM lateral asymmetry ratio mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmLateralAsymmetryRatioMedian(Measurement):
    """
    Median lateral FWHM asymmetry ratio for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM lateral asymmetry ratio median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmAxialAsymmetryRatioMean(Measurement):
    """
    Mean axial FWHM asymmetry ratio for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM axial asymmetry ratio mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class FwhmAxialAsymmetryRatioMedian(Measurement):
    """
    Median axial FWHM asymmetry ratio for the analyzed beads. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'title': 'FWHM axial asymmetry ratio median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFitAiryR2Z(Measurement):
    """
    Coefficient of determination (R^2) for the airy fit in the Z axis of the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead fit airy R2 Z'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFitAiryR2Y(Measurement):
    """
    Coefficient of determination (R^2) for the airy fit in the Y axis of the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead fit airy R2 Y'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFitAiryR2X(Measurement):
    """
    Coefficient of determination (R^2) for the airy fit in the X axis of the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead fit airy R2 X'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFitGaussianR2Z(Measurement):
    """
    Coefficient of determination (R^2) for the gaussian fit in the Z axis of the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead fit gaussian R2 Z'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFitGaussianR2Y(Measurement):
    """
    Coefficient of determination (R^2) for the gaussian fit in the Y axis of the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead fit gaussian R2 Y'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFitGaussianR2X(Measurement):
    """
    Coefficient of determination (R^2) for the gaussian fit in the X axis of the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead fit gaussian R2 X'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFwhmPixelZ(Measurement):
    """
    FWHM for the average bead in the Z axis in pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead FWHM pixel Z'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFwhmPixelY(Measurement):
    """
    FWHM for the average bead in the Y axis in pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead FWHM pixel Y'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFwhmPixelX(Measurement):
    """
    FWHM for the average bead in the X axis in pixels. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead FWHM pixel X'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFwhmMicronZ(Measurement):
    """
    Average FWHM for the beads in the Z axis in microns. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead FWHM micron Z'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFwhmMicronY(Measurement):
    """
    FWHM for the average bead in the Y axis in microns. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead FWHM micron Y'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFwhmMicronX(Measurement):
    """
    FWHM for the average bead in the X axis in microns. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead FWHM micron X'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFwhmLateralAsymmetryRatio(Measurement):
    """
    Lateral FWHM asymmetry ratio for the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead FWHM lateral asymmetry ratio'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadFwhmAxialAsymmetryRatio(Measurement):
    """
    Axial FWHM asymmetry ratio for the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead FWHM axial asymmetry ratio'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadIntensityIntegrated(Measurement):
    """
    Integrated intensity for the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead intensity integrated'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadIntensityMax(Measurement):
    """
    Maximum intensity for the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead intensity max'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class AverageBeadIntensityMin(Measurement):
    """
    Minimum intensity for the average bead. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'slot_usage': {'value': {'name': 'value', 'required': False}},
         'title': 'Average bead intensity min'})

    value: Optional[float] = Field(default=None, description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class CoRegistrationInputData(MetricsInputData):
    """
    Input data for coregistration measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration'})

    multiwavelength_beads_images: list[Image] = Field(default=..., description="""The image containing the beads Images. At least two channels are required. More than one image can be provided if the image conditions are the same.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CoRegistrationInputData']} })


class CoRegistrationInputParameters(MetricsInputParameters):
    """
    Input parameters for coregistration measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration'})

    bit_depth: Optional[int] = Field(default=None, description="""Detector bit depth""", ge=1, le=64, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters']} })
    saturation_threshold: Optional[float] = Field(default=0.01, description="""Tolerated saturation threshold. If the amount of saturated pixels is above this threshold, the image is considered as saturated and the analysis is not performed.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters'],
         'ifabsent': 'float(0.01)'} })
    snr_threshold: float = Field(default=10.0, description="""Signal to noise ratio threshold to be used for bead detection.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters'],
         'ifabsent': 'float(10.0)'} })
    min_lateral_distance_px: float = Field(default=20, description="""Minimal distance that has to separate laterally the beads represented in pixels. This distance is also used to calculate the minimal distance to the edge of the image.""", ge=10.0, le=100.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(20)'} })
    min_axial_distance_px: float = Field(default=20, description="""Minimal distance that has to separate axially the beads represented in pixels. This distance is also used to calculate the minimal distance to the edge of the image.""", ge=10.0, le=100.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(20)'} })
    sigma_min: float = Field(default=1.0, description="""Min value for the range of sigmas used in for the detection of the beads. Lower values will tend to include noisy pixels as beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(1.0)'} })
    sigma_max: float = Field(default=5.0, description="""Max value for the range of sigmas used in for the detection of the beads. Higher values will tend to detect larger objects as beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(5.0)'} })
    fitting_gaussian_r2_threshold: float = Field(default=0.95, description="""Threshold for the coefficient of determination (R^2) of the gaussian fit to be considered good.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters', 'CoRegistrationInputParameters'],
         'ifabsent': 'float(0.95)'} })
    reference_channel_nr: int = Field(default=0, description="""The channel number of the reference channel. This channel will be used to detect the beads and to align the images to.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CoRegistrationInputParameters'], 'ifabsent': 'integer(0)'} })
    robust_z_score_threshold: float = Field(default=2.0, description="""Threshold for the robust z-score of the 3d distance between beads to be considered good.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CoRegistrationInputParameters'], 'ifabsent': 'float(2.0)'} })


class CoRegistrationOutput(MetricsOutput):
    """
    Output data for coregistration measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration'})

    analyzed_bead_centers: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads that have been analyzed. One point shape will be provided per bead correctly detected. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    considered_bead_centers_lateral_edge: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as too close to the edge of the image. Measurements on these bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    considered_bead_centers_self_proximity: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as too close to another bead. Measurements on these bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    considered_bead_centers_axial_edge: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as too close to the top and or bottom of the image. Measurements on these bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    considered_bead_centers_outlier: Optional[list[Roi]] = Field(default=None, description="""The centers of the beads detected but considered as being outliers. Intensity robust z-score over requested threshold. Measurements on these bead not considered for the dataset analysis. One point will be provided per bead. One ROI per channel.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    bead_properties: Optional[Table] = Field(default=None, description="""Properties associated with the analysis of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsOutput', 'CoRegistrationOutput']} })
    image_properties: Optional[Table] = Field(default=None, description="""Properties associated with the analysis of the image.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CoRegistrationOutput', 'StageDriftOutput']} })
    processing_application: list[str] = Field(default=..., description="""The application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_version: list[str] = Field(default=..., description="""The version of the application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_entity: Optional[list[str]] = Field(default=None, description="""The entity that processed the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_datetime: datetime  = Field(default=..., description="""The datetime of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_log: Optional[str] = Field(default=None, description="""The log of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    warnings: Optional[list[str]] = Field(default=None, description="""The warnings of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    errors: Optional[list[str]] = Field(default=None, description="""The errors of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    validated: bool = Field(default=False, description="""Has the dataset been validated by a human""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput'], 'ifabsent': 'bool(false)'} })
    validation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    measurements: Optional[list[MeasurementsSeries]] = Field(default=None, description="""The measurement results of the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })
    comment: Optional[Comment] = Field(default=None, description="""A human readable comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })


class CoRegistrationMeasurement(HasChannel, MeasurementsSeries):
    """
    Measurement series for coregistration measurements related to the channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'mixins': ['HasChannel']})

    channel_name: str = Field(default=..., description="""Name of the channel""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    channel_nr: int = Field(default=..., description="""Number of the channel. The position it occupies in the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel', 'StageDriftInputParameters']} })
    ex_wavelength: Optional[int] = Field(default=None, description="""The excitation wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    em_wavelength: Optional[int] = Field(default=None, description="""The emission wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    measurements: list[Measurement] = Field(default=..., description="""A series of Measurements sharing the same conditional origin""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })


class TranslationAbsMeanX(Measurement):
    """
    The mean absolute translation in the x direction.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'title': 'Translation Abs Mean X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TranslationAbsMedianX(Measurement):
    """
    The median absolute translation in the x direction.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'title': 'Translation Abs Median X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TranslationAbsMeanY(Measurement):
    """
    The mean absolute translation in the y direction.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'title': 'Translation Abs Mean Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TranslationAbsMedianY(Measurement):
    """
    The median absolute translation in the y direction.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'title': 'Translation Abs Median Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TranslationAbsMeanZ(Measurement):
    """
    The mean absolute translation in the z direction.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'title': 'Translation Abs Mean Z'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class TranslationAbsMedianZ(Measurement):
    """
    The median absolute translation in the z direction.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'title': 'Translation Abs Median Z'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DistanceMean3D(Measurement):
    """
    The mean distance in the 3D space. Measured in physical units if pixel size is available. If no pixel size is available, the distance is not measured.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'title': 'Distance Mean 3D'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DistanceMedian3D(Measurement):
    """
    The median distance in the 3D space. Measured in physical units if pixel size is available. If no pixel size is available, the distance is not measured.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'title': 'Distance Median Micron 3D'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RotationMeanZ(Measurement):
    """
    The mean rotation in the z direction.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'title': 'Rotation Mean Z'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class LightSourcePowerInputData(MetricsInputData):
    """
    Input data for light source power measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power'})

    power_measurements: list[PowerMeasurement] = Field(default=..., description="""This is a collection of power measurements for different light sources.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSourcePowerInputData']} })


class LightSourcePowerInputParameters(MetricsInputParameters):
    """
    Input parameters for light source power measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power'})

    linearity_required_measurements: Optional[int] = Field(default=10, description="""The minimum number of measurements required to calculate power linearity.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSourcePowerInputParameters'], 'ifabsent': 'int(10)'} })
    short_term_stability_measurement_interval_seconds: Optional[float] = Field(default=1.0, description="""The measurement interval, in seconds, used to calculate short term power stability.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSourcePowerInputParameters'], 'ifabsent': 'float(1.0)'} })
    short_term_stability_required_measurements: Optional[int] = Field(default=300, description="""The minimum number of measurements required to calculate short term power stability.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSourcePowerInputParameters'], 'ifabsent': 'int(300)'} })
    short_term_stability_required_integration_time_seconds: Optional[float] = Field(default=0.1, description="""The minimum integration time, in seconds, required to calculate short term power stability.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSourcePowerInputParameters'], 'ifabsent': 'float(0.1)'} })
    long_term_stability_measurement_interval_seconds: Optional[float] = Field(default=30.0, description="""The measurement interval, in seconds, used to calculate long term power stability.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSourcePowerInputParameters'], 'ifabsent': 'float(30.0)'} })
    long_term_stability_required_measurements: Optional[int] = Field(default=240, description="""The minimum number of measurements required to calculate long term power stability.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSourcePowerInputParameters'], 'ifabsent': 'int(240)'} })
    long_term_stability_required_integration_time_seconds: Optional[float] = Field(default=1.0, description="""The minimum integration time, in seconds, required to calculate long term power stability.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSourcePowerInputParameters'], 'ifabsent': 'float(1.0)'} })


class LightSourcePowerOutput(MetricsOutput):
    """
    Output data for light source power measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power'})

    processing_application: list[str] = Field(default=..., description="""The application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_version: list[str] = Field(default=..., description="""The version of the application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_entity: Optional[list[str]] = Field(default=None, description="""The entity that processed the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_datetime: datetime  = Field(default=..., description="""The datetime of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_log: Optional[str] = Field(default=None, description="""The log of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    warnings: Optional[list[str]] = Field(default=None, description="""The warnings of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    errors: Optional[list[str]] = Field(default=None, description="""The errors of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    validated: bool = Field(default=False, description="""Has the dataset been validated by a human""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput'], 'ifabsent': 'bool(false)'} })
    validation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    measurements: Optional[list[MeasurementsSeries]] = Field(default=None, description="""The measurement results of the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })
    comment: Optional[Comment] = Field(default=None, description="""A human readable comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })


class LightSourcePowerMeasurement(HasMeasuredDevice, HasMeasuringInstrument, MeasurementsSeries):
    """
    Key measurements for light source power measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'mixins': ['HasMeasuringInstrument', 'HasMeasuredDevice']})

    measurement_location: Optional[MeasuringLocationEnum] = Field(default=None, description="""The location at which the measurement was taken.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSourcePowerMeasurement']} })
    measuring_instrument: Instrument = Field(default=..., description="""Instrument used to take the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasMeasuringInstrument']} })
    measured_device: Device = Field(default=..., description="""Device measured by measurement_device""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasMeasuredDevice']} })
    measurements: list[Measurement] = Field(default=..., description="""A series of Measurements sharing the same conditional origin""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })


class PowerMeasurement(Measurement):
    """
    A single power measurement for a light source.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power'})

    measurement_datetime: datetime  = Field(default=..., description="""The datetime of the measurement.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PowerMeasurement']} })
    power_set_point: Optional[float] = Field(default=None, description="""The power set point as a fraction of the nominal power of the light source.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PowerMeasurement']} })
    integration_time_seconds: Optional[float] = Field(default=None, description="""The integration time in seconds.""", ge=0.0, json_schema_extra = { "linkml_meta": {'domain_of': ['PowerMeasurement']} })
    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class NrOfMeasurements(Measurement):
    """
    The number of power measurements taken.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}},
         'title': 'Number of measurements'})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerMeanMw(Measurement):
    """
    The mean power measured in milliwatts.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Power mean mW'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerMedianMw(Measurement):
    """
    The median power measured in milliwatts.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Power median mW'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerStdMw(Measurement):
    """
    The standard deviation of the power measured in milliwatts.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Power standard deviation mW'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerMinMw(Measurement):
    """
    The minimum power measured in milliwatts.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Power minimum mW'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerMaxMw(Measurement):
    """
    The maximum power measured in milliwatts.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Power maximum mW'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerLinearityStartDatetime(Measurement):
    """
    The datetime of the first measurement used to calculate power linearity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'slot_usage': {'value': {'name': 'value', 'range': 'datetime'}},
         'title': 'Linearity start datetime'})

    value: datetime  = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerLinearityEndDatetime(Measurement):
    """
    The datetime of the last measurement used to calculate power linearity.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'slot_usage': {'value': {'name': 'value', 'range': 'datetime'}},
         'title': 'Linearity end datetime'})

    value: datetime  = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerLinearitySlope(Measurement):
    """
    The slope of the linear regression model that fits output power as a function of the set point.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Linearity slope'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerLinearityIntercept(Measurement):
    """
    The intercept of the linear regression model that fits output power as a function of the set point.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Linearity intercept'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerLinearityCoefficientOfDetermination(Measurement):
    """
    The coefficient of determination a linear regression model fits output power as a function of the set point.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Linearity coefficient of determination'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerLinearityPValue(Measurement):
    """
    The p-value of the linear regression model that fits output power as a function of the set point.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Linearity p-value'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class PowerLinearityStdErr(Measurement):
    """
    The standard error of the linear regression model that fits output power as a function of the set point.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Linearity standard error'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ShortTermPowerStabilityStartDatetime(Measurement):
    """
    The datetime of the first measurement used to calculate short term power stability.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'slot_usage': {'value': {'name': 'value', 'range': 'datetime'}},
         'title': 'Short term stability start datetime'})

    value: datetime  = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ShortTermPowerStabilityEndDatetime(Measurement):
    """
    The datetime of the last measurement used to calculate short term power stability.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'slot_usage': {'value': {'name': 'value', 'range': 'datetime'}},
         'title': 'Short term stability end datetime'})

    value: datetime  = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class ShortTermPowerStability(Measurement):
    """
    The short term stability of the light source
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Short term stability'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class LongTermPowerStabilityStartDatetime(Measurement):
    """
    The datetime of the first measurement used to calculate long term power stability.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'slot_usage': {'value': {'name': 'value', 'range': 'datetime'}},
         'title': 'Long term stability start datetime'})

    value: datetime  = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class LongTermPowerStabilityEndDatetime(Measurement):
    """
    The datetime of the last measurement used to calculate long term power stability.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'slot_usage': {'value': {'name': 'value', 'range': 'datetime'}},
         'title': 'Long term stability end datetime'})

    value: datetime  = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class LongTermPowerStability(Measurement):
    """
    The long term stability of the light source
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'title': 'Long term stability'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class StageDriftInputData(MetricsInputData):
    """
    Input data for the StageDrift analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift'})

    beads_images: list[Image] = Field(default=..., description="""The images containing the beads. Time-lapses is required in 2 or 3D.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StageDriftInputData']} })
    analysis_rois: Optional[list[Roi]] = Field(default=None, description="""ROIs with a single rectangle delimiting the regions to use for analysis. If not provided the analysis will be performed on the whole image.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StageDriftInputData']} })


class StageDriftInputParameters(MetricsInputParameters):
    """
    Input parameters for the StageDrift analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'slot_usage': {'channel_nr': {'ifabsent': 'integer(0)', 'name': 'channel_nr'}}})

    channel_nr: Optional[int] = Field(default=0, description="""The channel number to which the measurements apply""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel', 'StageDriftInputParameters'],
         'ifabsent': 'integer(0)'} })
    bit_depth: Optional[int] = Field(default=None, description="""Detector bit depth""", ge=1, le=64, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters']} })
    saturation_threshold: Optional[float] = Field(default=0.01, description="""Tolerated saturation threshold. If the amount of saturated pixels is above this threshold, the image is considered as saturated and the analysis is not performed.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters'],
         'ifabsent': 'float(0.01)'} })
    snr_threshold: float = Field(default=10.0, description="""Signal to noise ratio threshold to be used for bead detection.""", json_schema_extra = { "linkml_meta": {'domain_of': ['PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters'],
         'ifabsent': 'float(10.0)'} })
    reference_frame_nr: int = Field(default=0, description="""The number of the reference timepoint. This timepoint will be used as reference for all the measurements.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StageDriftInputParameters'], 'ifabsent': 'integer(0)'} })


class StageDriftOutput(MetricsOutput):
    """
    Output of the Stage Drift analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift'})

    image_properties: Optional[Table] = Field(default=None, description="""Properties associated with the analysis of the image.""", json_schema_extra = { "linkml_meta": {'domain_of': ['CoRegistrationOutput', 'StageDriftOutput']} })
    mean_square_displacements: Optional[Table] = Field(default=None, description="""Table containing mean square displacement measurements across the multiple images.""", json_schema_extra = { "linkml_meta": {'domain_of': ['StageDriftOutput']} })
    processing_application: list[str] = Field(default=..., description="""The application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_version: list[str] = Field(default=..., description="""The version of the application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_entity: Optional[list[str]] = Field(default=None, description="""The entity that processed the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_datetime: datetime  = Field(default=..., description="""The datetime of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_log: Optional[str] = Field(default=None, description="""The log of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    warnings: Optional[list[str]] = Field(default=None, description="""The warnings of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    errors: Optional[list[str]] = Field(default=None, description="""The errors of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    validated: bool = Field(default=False, description="""Has the dataset been validated by a human""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput'], 'ifabsent': 'bool(false)'} })
    validation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    measurements: Optional[list[MeasurementsSeries]] = Field(default=None, description="""The measurement results of the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })
    comment: Optional[Comment] = Field(default=None, description="""A human readable comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })


class StageDriftMeasurement(MeasurementsSeries):
    """
    Measurement results for the Stage Drift analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift'})

    measurements: list[Measurement] = Field(default=..., description="""A series of Measurements sharing the same conditional origin""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })


class StabilizationTimePointX(Measurement):
    """
    The timepoint at which the stage achieves relative stabilization in x.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'slot_usage': {'value': {'minimum_value': 0,
                                  'name': 'value',
                                  'range': 'integer'}}})

    value: int = Field(default=..., description="""The literal value of the measurement""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class StabilizationTimePointY(Measurement):
    """
    The timepoint at which the stage achieves relative stabilization in y.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'slot_usage': {'value': {'minimum_value': 0,
                                  'name': 'value',
                                  'range': 'integer'}},
         'title': 'Stabilization time point Y'})

    value: int = Field(default=..., description="""The literal value of the measurement""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class StabilizationTimePointZ(Measurement):
    """
    The timepoint at which the stage achieves relative stabilization in z.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'slot_usage': {'value': {'minimum_value': 0,
                                  'name': 'value',
                                  'range': 'integer'}},
         'title': 'Stabilization time point Z'})

    value: int = Field(default=..., description="""The literal value of the measurement""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class StabilizationTimePoint3D(Measurement):
    """
    The timepoint at which the stage achieves relative stabilization in 3d.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'slot_usage': {'value': {'minimum_value': 0,
                                  'name': 'value',
                                  'range': 'integer'}},
         'title': 'Stabilization time point 3D'})

    value: int = Field(default=..., description="""The literal value of the measurement""", ge=0, json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionPixelXMean(Measurement):
    """
    The mean relative position of the stage in x in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position pixel X mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionPixelXMedian(Measurement):
    """
    The median relative position of the stage in x in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position pixel X median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionPixelYMean(Measurement):
    """
    The mean relative position of the stage in y in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position pixel Y mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionPixelYMedian(Measurement):
    """
    The median relative position of the stage in y in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position pixel Y median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionPixelZMean(Measurement):
    """
    The mean relative position of the stage in z in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position pixel Z mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionPixelZMedian(Measurement):
    """
    The median relative position of the stage in z in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position pixel Z median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionMicronXMean(Measurement):
    """
    The mean relative position of the stage in x in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position micron X mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionMicronXMedian(Measurement):
    """
    The median relative position of the stage in x in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position micron X median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionMicronYMean(Measurement):
    """
    The mean relative position of the stage in y in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position micron Y mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionMicronYMedian(Measurement):
    """
    The median relative position of the stage in y in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position micron Y median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionMicronZMean(Measurement):
    """
    The mean relative position of the stage in z in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position micron Z mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class RelativePositionMicronZMedian(Measurement):
    """
    The median relative position of the stage in z in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Relative position micron Z median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementPixelXMean(Measurement):
    """
    The mean absolute displacement of the stage in x in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement pixel X mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementPixelXMedian(Measurement):
    """
    The median absolute displacement of the stage in x in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement pixel X median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementPixelYMean(Measurement):
    """
    The mean absolute displacement of the stage in y in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement pixel Y mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementPixelYMedian(Measurement):
    """
    The median absolute displacement of the stage in y in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement pixel Y median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementPixelZMean(Measurement):
    """
    The mean absolute displacement of the stage in z in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement pixel Z mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementPixelZMedian(Measurement):
    """
    The median absolute displacement of the stage in z in pixels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement pixel Z median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementMicronXMean(Measurement):
    """
    The mean absolute displacement of the stage in x in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement micron X mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementMicronXMedian(Measurement):
    """
    The median absolute displacement of the stage in x in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement micron X median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementMicronYMean(Measurement):
    """
    The mean absolute displacement of the stage in y in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement micron Y mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementMicronYMedian(Measurement):
    """
    The median absolute displacement of the stage in y in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement micron Y median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementMicronZMean(Measurement):
    """
    The mean absolute displacement of the stage in z in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement micron Z mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementMicronZMedian(Measurement):
    """
    The median absolute displacement of the stage in z in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement micron Z median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementMicron3DMean(Measurement):
    """
    The mean absolute displacement of the stage in 3d in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement micron 3D mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class DisplacementMicron3DMedian(Measurement):
    """
    The median absolute displacement of the stage in 3d in microns.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Displacement micron 3D median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class VelocityMicronPerSecXMean(Measurement):
    """
    The mean velocity at which the stage moves in x in microns per second.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Velocity micron per sec X mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class VelocityMicronPerSecXMedian(Measurement):
    """
    The median velocity at which the stage moves in x in microns per second.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Velocity micron per sec X median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class VelocityMicronPerSecYMean(Measurement):
    """
    The mean velocity at which the stage moves in y in microns per second.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Velocity micron per sec Y mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class VelocityMicronPerSecYMedian(Measurement):
    """
    The median velocity at which the stage moves in y in microns per second.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Velocity micron per sec Y median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class VelocityMicronPerSecZMean(Measurement):
    """
    The mean velocity at which the stage moves in z in microns per second.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Velocity micron per sec Z mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class VelocityMicronPerSecZMedian(Measurement):
    """
    The median velocity at which the stage moves in z in microns per second.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Velocity micron per sec Z median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class VelocityMicronPerSec3DMean(Measurement):
    """
    The mean velocity at which the stage moves in 3d in microns per second.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Velocity micron per sec 3D mean'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class VelocityMicronPerSec3DMedian(Measurement):
    """
    The median velocity at which the stage moves in 3d in microns per second.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'Velocity micron per sec 3D median'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdSlopePixelX(Measurement):
    """
    The slope of the MSD in x in pixels^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD slope pixel X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdSlopePixelY(Measurement):
    """
    The slope of the MSD in y in pixels^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD slope pixel Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdSlopePixelZ(Measurement):
    """
    The slope of the MSD in z in pixels^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD slope pixel Z'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdSlopeMicronX(Measurement):
    """
    The slope of the MSD in x in microns^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD slope micron X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdSlopeMicronY(Measurement):
    """
    The slope of the MSD in y in microns^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD slope micron Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdSlopeMicronZ(Measurement):
    """
    The slope of the MSD in z in microns^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD slope micron Z'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdSlopeMicron3D(Measurement):
    """
    The slope of the MSD in 3d in microns^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD slope micron 3D'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdInterceptPixelX(Measurement):
    """
    The intercept of the MSD in x in pixels^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD intercept pixel X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdInterceptPixelY(Measurement):
    """
    The intercept of the MSD in y in pixels^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD intercept pixel Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdInterceptPixelZ(Measurement):
    """
    The intercept of the MSD in z in pixels^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD intercept pixel Z'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdInterceptMicronX(Measurement):
    """
    The intercept of the MSD in x in microns^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD intercept micron X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdInterceptMicronY(Measurement):
    """
    The intercept of the MSD in y in microns^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD intercept micron Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdInterceptMicronZ(Measurement):
    """
    The intercept of the MSD in z in microns^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD intercept micron Z'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdInterceptMicron3D(Measurement):
    """
    The intercept of the MSD in 3d in microns^2.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD intercept micron 3D'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdR2X(Measurement):
    """
    The R^2 of the MSD in x.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD R2 X'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdR2Y(Measurement):
    """
    The R^2 of the MSD in y.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD R2 Y'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdR2Z(Measurement):
    """
    The R^2 of the MSD in z.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD R2 Z'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class MsdR23D(Measurement):
    """
    The R^2 of the MSD in 3d.# slots:
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'title': 'MSD R2 3D'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class UserExperimentInputData(MetricsInputData):
    """
    Input data for the UserExperiment analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/user_experiment'})

    user_experiment_images: list[Image] = Field(default=..., description="""The user_experiment images provided in the order TZYXC. More than one image can be provided if the image conditions are the same.""", json_schema_extra = { "linkml_meta": {'domain_of': ['UserExperimentInputData']} })
    orthogonal_rois: Optional[list[Roi]] = Field(default=None, description="""Rois containing a point shape where the orthogonal views are to be taken.""", json_schema_extra = { "linkml_meta": {'domain_of': ['UserExperimentInputData']} })
    profile_rois: Optional[list[Roi]] = Field(default=None, description="""Rois containing a line shape where a intensity profile is to be calculated.""", json_schema_extra = { "linkml_meta": {'domain_of': ['UserExperimentInputData']} })


class UserExperimentInputParameters(MetricsInputParameters):
    """
    Input parameters for the UserExperiment analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/user_experiment'})

    bit_depth: Optional[int] = Field(default=None, description="""Detector bit depth""", ge=1, le=64, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters']} })
    saturation_threshold: Optional[float] = Field(default=0.01, description="""Tolerated saturation threshold. If the amount of saturated pixels is above this threshold, the image is considered as saturated and the analysis is not performed.""", ge=0.0, le=1.0, json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationInputParameters',
                       'PSFBeadsInputParameters',
                       'CoRegistrationInputParameters',
                       'StageDriftInputParameters',
                       'UserExperimentInputParameters'],
         'ifabsent': 'float(0.01)'} })


class UserExperimentOutput(MetricsOutput):
    """
    Output data for the UserExperiment analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/user_experiment',
         'slot_usage': {'intensity_profiles': {'description': 'Intensity profiles '
                                                              'along the profile_rois '
                                                              'provided as input.',
                                               'name': 'intensity_profiles'}}})

    intensity_profiles: Optional[list[Table]] = Field(default=None, description="""Intensity profiles along the profile_rois provided as input.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FieldIlluminationOutput', 'UserExperimentOutput']} })
    orthogonal_images: Optional[list[OrthogonalImage]] = Field(default=None, description="""Orthogonal images created from the provided orthogonal_rois.""", json_schema_extra = { "linkml_meta": {'domain_of': ['UserExperimentOutput']} })
    fft_images: Optional[list[Image]] = Field(default=None, description="""Fourier space transforms of the input images.""", json_schema_extra = { "linkml_meta": {'domain_of': ['UserExperimentOutput']} })
    processing_application: list[str] = Field(default=..., description="""The application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_version: list[str] = Field(default=..., description="""The version of the application used to process the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_entity: Optional[list[str]] = Field(default=None, description="""The entity that processed the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_datetime: datetime  = Field(default=..., description="""The datetime of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    processing_log: Optional[str] = Field(default=None, description="""The log of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    warnings: Optional[list[str]] = Field(default=None, description="""The warnings of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    errors: Optional[list[str]] = Field(default=None, description="""The errors of the processing by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    validated: bool = Field(default=False, description="""Has the dataset been validated by a human""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput'], 'ifabsent': 'bool(false)'} })
    validation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the validation""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })
    measurements: Optional[list[MeasurementsSeries]] = Field(default=None, description="""The measurement results of the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })
    comment: Optional[Comment] = Field(default=None, description="""A human readable comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput']} })


class UserExperimentMeasurement(HasChannel, MeasurementsSeries):
    """
    Measurement results for the UserExperiment analysis related to the channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/user_experiment',
         'mixins': ['HasChannel']})

    channel_name: str = Field(default=..., description="""Name of the channel""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    channel_nr: int = Field(default=..., description="""Number of the channel. The position it occupies in the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel', 'StageDriftInputParameters']} })
    ex_wavelength: Optional[int] = Field(default=None, description="""The excitation wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    em_wavelength: Optional[int] = Field(default=None, description="""The emission wavelength used during acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasChannel']} })
    measurements: list[Measurement] = Field(default=..., description="""A series of Measurements sharing the same conditional origin""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsOutput', 'MeasurementsSeries']} })


class VariationCoefficient(Measurement):
    """
    The variation coefficient of the signal of the image. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/user_experiment'})

    value: float = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class SaturatedChannels(Measurement):
    """
    The channels that are saturated in the image. One value per channel.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/user_experiment',
         'slot_usage': {'value': {'name': 'value', 'range': 'integer'}}})

    value: int = Field(default=..., description="""The literal value of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })
    error: Optional[float] = Field(default=None, description="""The literal indicating the systematic error measured""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    units: Optional[str] = Field(default=None, description="""The units of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    domain: Optional[DomainEnum] = Field(default=None, description="""Enum describing the domain of the measurement""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    dimension: Optional[DimensionEnum] = Field(default=None, description="""Enum describing in which dimension the measurement is taken""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })
    aggregation_method: Optional[AggregationMethodEnum] = Field(default=None, description="""Method used to aggregate the measurements""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement']} })


class NamedObject(ConfiguredBaseModel):
    """
    An object with a name and a description
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class DataReference(ConfiguredBaseModel):
    """
    A reference to a data resource
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi',
         'unique_keys': {'omero_reference': {'description': 'A metrics object is '
                                                            'uniquely identified by a '
                                                            'combination of its OMERO '
                                                            'attributes',
                                             'unique_key_name': 'omero_reference',
                                             'unique_key_slots': ['omero_host',
                                                                  'omero_object_type',
                                                                  'omero_object_id']}}})

    data_uri: Optional[str] = Field(default=None, description="""The URI of the object data""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataReference']} })
    omero_host: Optional[str] = Field(default=None, description="""The host of the OMERO server""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataReference']} })
    omero_port: Optional[int] = Field(default=None, description="""The port of the OMERO server""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataReference']} })
    omero_object_type: Optional[OMEROObjectTypeEnum] = Field(default=None, description="""The type of the OMERO object""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataReference']} })
    omero_object_id: Optional[int] = Field(default=None, description="""The ID of the OMERO object""", json_schema_extra = { "linkml_meta": {'domain_of': ['DataReference']} })


class HasDataReference(ConfiguredBaseModel):
    """
    A mixim adding references to external data
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi',
         'mixin': True})

    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })


class MetricsObject(HasDataReference, NamedObject):
    """
    A base object for all microscope-metrics objects.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'mixins': ['HasDataReference']})

    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Comment(MetricsObject):
    """
    A comment
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core'})

    comment_datetime: datetime  = Field(default=..., description="""The datetime to which the comment is referring""", json_schema_extra = { "linkml_meta": {'domain_of': ['Comment']} })
    author: Optional[Experimenter] = Field(default=None, description="""The author of the comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['Comment']} })
    comment_type: CommentTypesEnum = Field(default=..., description="""The type of the comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['Comment']} })
    text: str = Field(default=..., description="""The text of the comment""", json_schema_extra = { "linkml_meta": {'domain_of': ['Comment']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class MetricsDatasetCollection(MetricsObject):
    """
    A collection of microscope-metrics datasets
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core'})

    dataset_collection: Optional[list[MetricsDataset]] = Field(default=None, description="""The datasets of the collection""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDatasetCollection']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class HarmonizedMetricsDatasetCollection(MetricsDatasetCollection):
    """
    A collection of harmonized microscope-metrics datasets. All of the datasets in the collection share the same analysis and processing parameters.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core'})

    dataset_class: str = Field(default=..., description="""The class of the datasets in the collection""", json_schema_extra = { "linkml_meta": {'domain_of': ['HarmonizedMetricsDatasetCollection']} })
    dataset_collection: Optional[list[MetricsDataset]] = Field(default=None, description="""The datasets of the collection""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDatasetCollection']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class MetricsDataset(MetricsObject):
    """
    A base object on which microscope-metrics runs the analysis
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core',
         'tree_root': True})

    input_data: Any = Field(default=..., description="""The input data for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    output: Optional[Any] = Field(default=None, description="""The output of the analysis""", json_schema_extra = { "linkml_meta": {'abstract': True, 'domain_of': ['MetricsDataset']} })
    microscope: Microscope = Field(default=..., description="""The microscope that was used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    experimenter: Optional[Experimenter] = Field(default=None, description="""The experimenter that performed the imaging experiment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_protocol: Optional[Protocol] = Field(default=None, description="""The protocol used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_start_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition start""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_end_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition end""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    processed: bool = Field(default=False, description="""Has the dataset been processed by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset'], 'ifabsent': 'bool(false)'} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Table(MetricsObject):
    """
    A microscope-metrics table
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/core'})

    columns: list[Column] = Field(default=..., description="""The columns of the table""", json_schema_extra = { "linkml_meta": {'domain_of': ['Table'], 'implements': ['linkml:elements']} })
    table_data: Optional[Any] = Field(default=None, description="""A non-required slot for non-serializable table data object""", json_schema_extra = { "linkml_meta": {'domain_of': ['Table']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class FieldIlluminationDataset(MetricsDataset, HasInputParametersMixin, HasSampleMixin):
    """
    A field illumination dataset
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/field_illumination',
         'mixins': ['HasSampleMixin', 'HasInputParametersMixin'],
         'slot_usage': {'input_data': {'name': 'input_data',
                                       'range': 'FieldIlluminationInputData'},
                        'input_parameters': {'name': 'input_parameters',
                                             'range': 'FieldIlluminationInputParameters'},
                        'output': {'name': 'output',
                                   'range': 'FieldIlluminationOutput'},
                        'sample': {'name': 'sample', 'range': 'HomogeneousField'}}})

    sample: Optional[HomogeneousField] = Field(default=None, description="""The physical sample that was imaged""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasSampleMixin']} })
    input_parameters: Optional[FieldIlluminationInputParameters] = Field(default=None, description="""The input parameters for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasInputParametersMixin']} })
    input_data: FieldIlluminationInputData = Field(default=..., description="""The input data for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    output: Optional[FieldIlluminationOutput] = Field(default=None, description="""The output of the analysis""", json_schema_extra = { "linkml_meta": {'abstract': True, 'domain_of': ['MetricsDataset']} })
    microscope: Microscope = Field(default=..., description="""The microscope that was used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    experimenter: Optional[Experimenter] = Field(default=None, description="""The experimenter that performed the imaging experiment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_protocol: Optional[Protocol] = Field(default=None, description="""The protocol used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_start_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition start""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_end_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition end""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    processed: bool = Field(default=False, description="""Has the dataset been processed by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset'], 'ifabsent': 'bool(false)'} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class PSFBeadsDataset(MetricsDataset, HasInputParametersMixin, HasSampleMixin):
    """
    A PSF beads dataset
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/psf_beads',
         'mixins': ['HasSampleMixin', 'HasInputParametersMixin'],
         'slot_usage': {'input_data': {'name': 'input_data',
                                       'range': 'PSFBeadsInputData'},
                        'input_parameters': {'name': 'input_parameters',
                                             'range': 'PSFBeadsInputParameters'},
                        'output': {'name': 'output', 'range': 'PSFBeadsOutput'},
                        'sample': {'name': 'sample', 'range': 'PSFBeads'}}})

    sample: Optional[PSFBeads] = Field(default=None, description="""The physical sample that was imaged""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasSampleMixin']} })
    input_parameters: Optional[PSFBeadsInputParameters] = Field(default=None, description="""The input parameters for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasInputParametersMixin']} })
    input_data: PSFBeadsInputData = Field(default=..., description="""The input data for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    output: Optional[PSFBeadsOutput] = Field(default=None, description="""The output of the analysis""", json_schema_extra = { "linkml_meta": {'abstract': True, 'domain_of': ['MetricsDataset']} })
    microscope: Microscope = Field(default=..., description="""The microscope that was used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    experimenter: Optional[Experimenter] = Field(default=None, description="""The experimenter that performed the imaging experiment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_protocol: Optional[Protocol] = Field(default=None, description="""The protocol used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_start_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition start""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_end_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition end""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    processed: bool = Field(default=False, description="""Has the dataset been processed by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset'], 'ifabsent': 'bool(false)'} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class CoRegistrationDataset(MetricsDataset, HasInputParametersMixin, HasSampleMixin):
    """
    A dataset containing the results of the coregistration analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/coregistration',
         'mixins': ['HasSampleMixin', 'HasInputParametersMixin'],
         'slot_usage': {'input_data': {'name': 'input_data',
                                       'range': 'CoRegistrationInputData'},
                        'input_parameters': {'name': 'input_parameters',
                                             'range': 'CoRegistrationInputParameters'},
                        'output': {'name': 'output', 'range': 'CoRegistrationOutput'},
                        'sample': {'name': 'sample', 'range': 'MultiWavelengthBeads'}}})

    sample: Optional[MultiWavelengthBeads] = Field(default=None, description="""The physical sample that was imaged""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasSampleMixin']} })
    input_parameters: Optional[CoRegistrationInputParameters] = Field(default=None, description="""The input parameters for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasInputParametersMixin']} })
    input_data: CoRegistrationInputData = Field(default=..., description="""The input data for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    output: Optional[CoRegistrationOutput] = Field(default=None, description="""The output of the analysis""", json_schema_extra = { "linkml_meta": {'abstract': True, 'domain_of': ['MetricsDataset']} })
    microscope: Microscope = Field(default=..., description="""The microscope that was used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    experimenter: Optional[Experimenter] = Field(default=None, description="""The experimenter that performed the imaging experiment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_protocol: Optional[Protocol] = Field(default=None, description="""The protocol used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_start_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition start""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_end_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition end""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    processed: bool = Field(default=False, description="""Has the dataset been processed by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset'], 'ifabsent': 'bool(false)'} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class LightSourcePowerDataset(MetricsDataset, HasInputParametersMixin):
    """
    Power measurements dataset. A collection of power measurements.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power',
         'mixins': ['HasInputParametersMixin'],
         'slot_usage': {'input_data': {'name': 'input_data',
                                       'range': 'LightSourcePowerInputData'},
                        'input_parameters': {'name': 'input_parameters',
                                             'range': 'LightSourcePowerInputParameters'},
                        'output': {'name': 'output',
                                   'range': 'LightSourcePowerOutput'}}})

    input_parameters: Optional[LightSourcePowerInputParameters] = Field(default=None, description="""The input parameters for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasInputParametersMixin']} })
    input_data: LightSourcePowerInputData = Field(default=..., description="""The input data for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    output: Optional[LightSourcePowerOutput] = Field(default=None, description="""The output of the analysis""", json_schema_extra = { "linkml_meta": {'abstract': True, 'domain_of': ['MetricsDataset']} })
    microscope: Microscope = Field(default=..., description="""The microscope that was used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    experimenter: Optional[Experimenter] = Field(default=None, description="""The experimenter that performed the imaging experiment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_protocol: Optional[Protocol] = Field(default=None, description="""The protocol used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_start_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition start""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_end_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition end""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    processed: bool = Field(default=False, description="""Has the dataset been processed by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset'], 'ifabsent': 'bool(false)'} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class StageDriftDataset(MetricsDataset, HasInputParametersMixin, HasSampleMixin):
    """
    A dataset containing the results of the StageDrift analysis.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/stage_drift',
         'mixins': ['HasSampleMixin', 'HasInputParametersMixin'],
         'slot_usage': {'input_data': {'name': 'input_data',
                                       'range': 'StageDriftInputData'},
                        'input_parameters': {'name': 'input_parameters',
                                             'range': 'StageDriftInputParameters'},
                        'output': {'name': 'output', 'range': 'StageDriftOutput'},
                        'sample': {'name': 'sample', 'range': 'NonPSFBeads'}}})

    sample: Optional[NonPSFBeads] = Field(default=None, description="""The physical sample that was imaged""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasSampleMixin']} })
    input_parameters: Optional[StageDriftInputParameters] = Field(default=None, description="""The input parameters for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasInputParametersMixin']} })
    input_data: StageDriftInputData = Field(default=..., description="""The input data for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    output: Optional[StageDriftOutput] = Field(default=None, description="""The output of the analysis""", json_schema_extra = { "linkml_meta": {'abstract': True, 'domain_of': ['MetricsDataset']} })
    microscope: Microscope = Field(default=..., description="""The microscope that was used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    experimenter: Optional[Experimenter] = Field(default=None, description="""The experimenter that performed the imaging experiment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_protocol: Optional[Protocol] = Field(default=None, description="""The protocol used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_start_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition start""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_end_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition end""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    processed: bool = Field(default=False, description="""Has the dataset been processed by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset'], 'ifabsent': 'bool(false)'} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class UserExperimentDataset(MetricsDataset, HasInputParametersMixin, HasSampleMixin):
    """
    A dataset of non-standardized microscope samples produced during regular operation of a research project.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/user_experiment',
         'mixins': ['HasSampleMixin', 'HasInputParametersMixin'],
         'slot_usage': {'input_data': {'name': 'input_data',
                                       'range': 'UserExperimentInputData'},
                        'input_parameters': {'name': 'input_parameters',
                                             'range': 'UserExperimentInputParameters'},
                        'output': {'name': 'output', 'range': 'UserExperimentOutput'},
                        'sample': {'name': 'sample', 'range': 'UserExperiment'}}})

    sample: Optional[UserExperiment] = Field(default=None, description="""The physical sample that was imaged""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasSampleMixin']} })
    input_parameters: Optional[UserExperimentInputParameters] = Field(default=None, description="""The input parameters for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasInputParametersMixin']} })
    input_data: UserExperimentInputData = Field(default=..., description="""The input data for the analysis""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    output: Optional[UserExperimentOutput] = Field(default=None, description="""The output of the analysis""", json_schema_extra = { "linkml_meta": {'abstract': True, 'domain_of': ['MetricsDataset']} })
    microscope: Microscope = Field(default=..., description="""The microscope that was used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    experimenter: Optional[Experimenter] = Field(default=None, description="""The experimenter that performed the imaging experiment""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_protocol: Optional[Protocol] = Field(default=None, description="""The protocol used to acquire the dataset""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_start_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition start""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    acquisition_end_datetime: datetime  = Field(default=..., description="""The datetime of the acquisition end""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset']} })
    processed: bool = Field(default=False, description="""Has the dataset been processed by microscope-metrics""", json_schema_extra = { "linkml_meta": {'domain_of': ['MetricsDataset'], 'ifabsent': 'bool(false)'} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class MicroscopeCollection(ConfiguredBaseModel):
    """
    A collection of microscopes
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    microscope_collection: list[Microscope] = Field(default=..., description="""The microscopes of the collection""", json_schema_extra = { "linkml_meta": {'domain_of': ['MicroscopeCollection']} })


class Device(NamedObject):
    """
    An artefact or technical entity that provides one or more operational capabilities
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    manufacturer: Optional[str] = Field(default=None, description="""A manufacturer""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    model: Optional[str] = Field(default=None, description="""The model of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    serial_number: Optional[str] = Field(default=None, description="""The serial number of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class LightSource(Device):
    """
    A light source.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power'})

    wavelength_nm: Optional[float] = Field(default=None, description="""The wavelength of the light source in nanometers.""", json_schema_extra = { "linkml_meta": {'domain_of': ['LightSource']} })
    manufacturer: Optional[str] = Field(default=None, description="""A manufacturer""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    model: Optional[str] = Field(default=None, description="""The model of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    serial_number: Optional[str] = Field(default=None, description="""The serial number of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Instrument(Device):
    """
    A device specifically designed or configured to observe, measure, detect, analyse, or assess properties, phenomena, or processes.

    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    manufacturer: Optional[str] = Field(default=None, description="""A manufacturer""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    model: Optional[str] = Field(default=None, description="""The model of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    serial_number: Optional[str] = Field(default=None, description="""The serial number of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class PowerMeter(Instrument):
    """
    A power meter used to measure the power of a light source.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/analyses/light_source_power'})

    manufacturer: Optional[str] = Field(default=None, description="""A manufacturer""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    model: Optional[str] = Field(default=None, description="""The model of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    serial_number: Optional[str] = Field(default=None, description="""The serial number of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Microscope(Instrument, HasDataReference):
    """
    A microscope
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi',
         'mixins': ['HasDataReference']})

    microscope_type: Optional[list[MicroscopeTypeEnum]] = Field(default=None, description="""The type of the microscope""", json_schema_extra = { "linkml_meta": {'domain_of': ['Microscope']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    manufacturer: Optional[str] = Field(default=None, description="""A manufacturer""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    model: Optional[str] = Field(default=None, description="""The model of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    serial_number: Optional[str] = Field(default=None, description="""The serial number of a device""", json_schema_extra = { "linkml_meta": {'domain_of': ['Device']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Sample(NamedObject):
    """
    A sample is a standard physical object that is imaged by a microscope
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class HomogeneousField(Sample):
    """
    An homogeneous field.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/samples/homogeneous_field'})

    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class FluorescentHomogeneousThickField(HomogeneousField):
    """
    An homogeneous field with a fluorescent thick sample. Similar to the Chroma slides.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/samples/homogeneous_field'})

    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class FluorescentHomogeneousThinField(HomogeneousField):
    """
    An homogeneous field with a fluorescent thin sample. Similar to a dye thin layer.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/samples/homogeneous_field'})

    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class FLuorescentBeads(Sample):
    """
    A sample of fluorescent beads.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/samples/beads'})

    bead_diameter_micron: float = Field(default=..., description="""The diameter of the beads in the sample measured in microns.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    excitation_wavelengths_nm: list[float] = Field(default=..., description="""The excitation wavelength of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    emission_wavelengths_nm: list[float] = Field(default=..., description="""The emission wavelength of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class MultiWavelengthBeads(FLuorescentBeads):
    """
    A sample of beads fluorescent in different wavelengths.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/samples/beads'})

    bead_diameter_micron: float = Field(default=..., description="""The diameter of the beads in the sample measured in microns.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    excitation_wavelengths_nm: list[float] = Field(default=..., description="""The excitation wavelength of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    emission_wavelengths_nm: list[float] = Field(default=..., description="""The emission wavelength of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class PSFBeads(FLuorescentBeads):
    """
    A sample of beads with subresolution size used for PSF estimation.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/samples/beads'})

    bead_diameter_micron: float = Field(default=..., description="""The diameter of the beads in the sample measured in microns.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    excitation_wavelengths_nm: list[float] = Field(default=..., description="""The excitation wavelength of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    emission_wavelengths_nm: list[float] = Field(default=..., description="""The emission wavelength of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class NonPSFBeads(FLuorescentBeads):
    """
    A sample of beads without subresolution size.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/samples/beads'})

    bead_diameter_micron: float = Field(default=..., description="""The diameter of the beads in the sample measured in microns.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    excitation_wavelengths_nm: list[float] = Field(default=..., description="""The excitation wavelength of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    emission_wavelengths_nm: list[float] = Field(default=..., description="""The emission wavelength of the beads.""", json_schema_extra = { "linkml_meta": {'domain_of': ['FLuorescentBeads']} })
    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class UserExperiment(Sample):
    """
    A non-standardized microscope sample produced during regular operation of a research project.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/samples/user_sample'})

    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class LightSourcePower(Sample):
    """
    A sample providing measurements on light source power.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/samples/light_source_power'})

    preparation_protocol: Protocol = Field(default=..., description="""The protocol used to prepare a sample""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    preparation_datetime: Optional[datetime ] = Field(default=None, description="""The datetime when the sample was prepared""", json_schema_extra = { "linkml_meta": {'domain_of': ['Sample']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Protocol(NamedObject):
    """
    Set of instructions for preparing a sample or acquiring data
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    version: str = Field(default=..., description="""The version of the protocol""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    authors: Optional[list[Experimenter]] = Field(default=None, description="""The authors of the protocol""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    url: str = Field(default=..., description="""The URL where the protocol can be found""", json_schema_extra = { "linkml_meta": {'domain_of': ['Protocol']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Experimenter(NamedObject):
    """
    The person that performed the experiment or developed the protocol
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    orcid: Optional[str] = Field(default=None, description="""The ORCID of the experimenter""", json_schema_extra = { "linkml_meta": {'domain_of': ['Experimenter']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Image(HasDataReference, NamedObject):
    """
    A microscope-metrics image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi',
         'mixins': ['HasDataReference']})

    acquisition_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    voxel_size_x_micron: Optional[float] = Field(default=None, description="""The physical size in the voxel in the x dimension in microns""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    voxel_size_y_micron: Optional[float] = Field(default=None, description="""The physical size in the voxel in the y dimension in microns""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    voxel_size_z_micron: Optional[float] = Field(default=None, description="""The physical size in the voxel in the z dimension in microns""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    shape_x: int = Field(default=..., description="""The shape of an image in the x dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    shape_y: int = Field(default=..., description="""The shape of an image in the y dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    shape_z: int = Field(default=1, description="""The shape of an image in the z dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'ifabsent': 'int(1)'} })
    shape_c: int = Field(default=1, description="""The shape of an image in the c dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'ifabsent': 'int(1)'} })
    shape_t: int = Field(default=1, description="""The shape of an image in the t dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'ifabsent': 'int(1)'} })
    time_series: Optional[TimeSeries] = Field(default=None, description="""A series representing time for time-lapse images.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'implements': ['linkml:axis0']} })
    channel_series: Optional[ChannelSeries] = Field(default=None, description="""A series representing channels for multi-channel images.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'implements': ['linkml:axis4']} })
    source_images: Optional[list[DataReference]] = Field(default=None, description="""A list of references linking to the images that were used as a source""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    array_data: Optional[Any] = Field(default=None, description="""A non-required slot for non-serializable array data object""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class ImageMask(Image):
    """
    A mask image. Either a binary image or a label image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    acquisition_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    voxel_size_x_micron: Optional[float] = Field(default=None, description="""The physical size in the voxel in the x dimension in microns""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    voxel_size_y_micron: Optional[float] = Field(default=None, description="""The physical size in the voxel in the y dimension in microns""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    voxel_size_z_micron: Optional[float] = Field(default=None, description="""The physical size in the voxel in the z dimension in microns""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    shape_x: int = Field(default=..., description="""The shape of an image in the x dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    shape_y: int = Field(default=..., description="""The shape of an image in the y dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    shape_z: int = Field(default=1, description="""The shape of an image in the z dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'ifabsent': 'int(1)'} })
    shape_c: int = Field(default=1, description="""The shape of an image in the c dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'ifabsent': 'int(1)'} })
    shape_t: int = Field(default=1, description="""The shape of an image in the t dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'ifabsent': 'int(1)'} })
    time_series: Optional[TimeSeries] = Field(default=None, description="""A series representing time for time-lapse images.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'implements': ['linkml:axis0']} })
    channel_series: Optional[ChannelSeries] = Field(default=None, description="""A series representing channels for multi-channel images.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'implements': ['linkml:axis4']} })
    source_images: Optional[list[DataReference]] = Field(default=None, description="""A list of references linking to the images that were used as a source""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    array_data: Optional[Any] = Field(default=None, description="""A non-required slot for non-serializable array data object""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class OrthogonalImage(Image):
    """
    An image that is orthogonal to the main image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    source_roi: Roi = Field(default=..., description="""The source ROI of the orthogonal image. The ROI has to contain a single point shape.""", json_schema_extra = { "linkml_meta": {'domain_of': ['OrthogonalImage']} })
    axis: PlaneAxisEnum = Field(default=..., description="""The axis of the orthogonal image""", json_schema_extra = { "linkml_meta": {'domain_of': ['OrthogonalImage']} })
    acquisition_datetime: Optional[datetime ] = Field(default=None, description="""The datetime of the acquisition""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    voxel_size_x_micron: Optional[float] = Field(default=None, description="""The physical size in the voxel in the x dimension in microns""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    voxel_size_y_micron: Optional[float] = Field(default=None, description="""The physical size in the voxel in the y dimension in microns""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    voxel_size_z_micron: Optional[float] = Field(default=None, description="""The physical size in the voxel in the z dimension in microns""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    shape_x: int = Field(default=..., description="""The shape of an image in the x dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    shape_y: int = Field(default=..., description="""The shape of an image in the y dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    shape_z: int = Field(default=1, description="""The shape of an image in the z dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'ifabsent': 'int(1)'} })
    shape_c: int = Field(default=1, description="""The shape of an image in the c dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'ifabsent': 'int(1)'} })
    shape_t: int = Field(default=1, description="""The shape of an image in the t dimension""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'ifabsent': 'int(1)'} })
    time_series: Optional[TimeSeries] = Field(default=None, description="""A series representing time for time-lapse images.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'implements': ['linkml:axis0']} })
    channel_series: Optional[ChannelSeries] = Field(default=None, description="""A series representing channels for multi-channel images.""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image'], 'implements': ['linkml:axis4']} })
    source_images: Optional[list[DataReference]] = Field(default=None, description="""A list of references linking to the images that were used as a source""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    array_data: Optional[Any] = Field(default=None, description="""A non-required slot for non-serializable array data object""", json_schema_extra = { "linkml_meta": {'domain_of': ['Image']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class ChannelSeries(ConfiguredBaseModel):
    """
    A series representing channels
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi',
         'implements': ['linkml:OneDimensionalSeries']})

    channels: list[Channel] = Field(default=..., description="""The channels of the ChannelSeries""", json_schema_extra = { "linkml_meta": {'domain_of': ['ChannelSeries'], 'implements': ['linkml:elements']} })


class Channel(HasDataReference, NamedObject):
    """
    A image channel
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi',
         'mixins': ['HasDataReference']})

    excitation_wavelength_nm: Optional[float] = Field(default=None, description="""The excitation wavelength in nm""", json_schema_extra = { "linkml_meta": {'domain_of': ['Channel']} })
    emission_wavelength_nm: Optional[float] = Field(default=None, description="""The emission wavelength in nm""", json_schema_extra = { "linkml_meta": {'domain_of': ['Channel']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class TimeSeries(ConfiguredBaseModel):
    """
    A series whose values represent time
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi',
         'implements': ['linkml:OneDimensionalSeries']})

    time_points_sec: list[float] = Field(default=..., description="""The relative times at which the time series were acquired in seconds""", json_schema_extra = { "linkml_meta": {'domain_of': ['TimeSeries'], 'implements': ['linkml:elements']} })


class Column(NamedObject):
    """
    Attributes of a column
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    source_reference: Optional[DataReference] = Field(default=None, description="""The source object of the column""", json_schema_extra = { "linkml_meta": {'domain_of': ['Column']} })
    data_type: str = Field(default="str", description="""The data type of the column""", json_schema_extra = { "linkml_meta": {'domain_of': ['Column'], 'ifabsent': 'string(str)'} })
    values: Optional[list[str]] = Field(default=None, description="""An optional container for the values of the column""", json_schema_extra = { "linkml_meta": {'domain_of': ['Column']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class SpaceCoordinate(ConfiguredBaseModel):
    """
    A coordinate in a space dimension
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    value: float = Field(default=..., description="""The value of the coordinate in pixels""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })


class TimeCoordinate(ConfiguredBaseModel):
    """
    A coordinate in time
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    value: int = Field(default=..., description="""The value of the coordinate in frames""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })


class ChannelCoordinate(ConfiguredBaseModel):
    """
    A coordinate in a channel dimension
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    value: int = Field(default=..., description="""The order of the channel in the image""", json_schema_extra = { "linkml_meta": {'domain_of': ['Measurement',
                       'SpaceCoordinate',
                       'TimeCoordinate',
                       'ChannelCoordinate']} })


class Roi(HasDataReference, NamedObject):
    """
    A ROI (Region Of Interest). Collection of shapes and an image to which they are applied
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi',
         'mixins': ['HasDataReference']})

    points: Optional[list[Point]] = Field(default=None, description="""A list of points included in the ROI""", json_schema_extra = { "linkml_meta": {'domain_of': ['Roi']} })
    lines: Optional[list[Line]] = Field(default=None, description="""A list of lines included in the ROI""", json_schema_extra = { "linkml_meta": {'domain_of': ['Roi']} })
    rectangles: Optional[list[Rectangle]] = Field(default=None, description="""A list of rectangles included in the ROI""", json_schema_extra = { "linkml_meta": {'domain_of': ['Roi']} })
    ellipses: Optional[list[Ellipse]] = Field(default=None, description="""A list of ellipses included in the ROI""", json_schema_extra = { "linkml_meta": {'domain_of': ['Roi']} })
    polygons: Optional[list[Polygon]] = Field(default=None, description="""A list of polygons included in the ROI""", json_schema_extra = { "linkml_meta": {'domain_of': ['Roi']} })
    masks: Optional[list[Mask]] = Field(default=None, description="""A list of masks included in the ROI""", json_schema_extra = { "linkml_meta": {'domain_of': ['Roi']} })
    data_reference: Optional[DataReference] = Field(default=None, description="""A reference to the data""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    linked_references: Optional[list[DataReference]] = Field(default=None, description="""A list of linked references""", json_schema_extra = { "linkml_meta": {'domain_of': ['HasDataReference']} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Shape(NamedObject):
    """
    A shape
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    z_coord: Optional[SpaceCoordinate] = Field(default=None, description="""The z coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    c_coord: Optional[ChannelCoordinate] = Field(default=None, description="""The c coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    t_coord: Optional[TimeCoordinate] = Field(default=None, description="""The t coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    fill_color: Optional[Color] = Field(default=None, description="""The fill color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_color: Optional[Color] = Field(default=None, description="""The stroke color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_width: Optional[int] = Field(default=1, description="""The stroke width of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape'], 'ifabsent': 'int(1)'} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Point(Shape):
    """
    A point as defined by x and y coordinates
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    x_coord: SpaceCoordinate = Field(default=..., description="""The x coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })
    y_coord: SpaceCoordinate = Field(default=..., description="""The y coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })
    z_coord: Optional[SpaceCoordinate] = Field(default=None, description="""The z coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    c_coord: Optional[ChannelCoordinate] = Field(default=None, description="""The c coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    t_coord: Optional[TimeCoordinate] = Field(default=None, description="""The t coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    fill_color: Optional[Color] = Field(default=None, description="""The fill color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_color: Optional[Color] = Field(default=None, description="""The stroke color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_width: Optional[int] = Field(default=1, description="""The stroke width of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape'], 'ifabsent': 'int(1)'} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Line(Shape):
    """
    A line as defined by x1, y1, x2, y2 coordinates
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    x1_coord: SpaceCoordinate = Field(default=..., description="""The x coordinate of the first point of the line""", json_schema_extra = { "linkml_meta": {'domain_of': ['Line']} })
    y1_coord: SpaceCoordinate = Field(default=..., description="""The y coordinate of the first point of the line""", json_schema_extra = { "linkml_meta": {'domain_of': ['Line']} })
    x2_coord: SpaceCoordinate = Field(default=..., description="""The x coordinate of the second point of the line""", json_schema_extra = { "linkml_meta": {'domain_of': ['Line']} })
    y2_coord: SpaceCoordinate = Field(default=..., description="""The y coordinate of the second point of the line""", json_schema_extra = { "linkml_meta": {'domain_of': ['Line']} })
    z_coord: Optional[SpaceCoordinate] = Field(default=None, description="""The z coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    c_coord: Optional[ChannelCoordinate] = Field(default=None, description="""The c coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    t_coord: Optional[TimeCoordinate] = Field(default=None, description="""The t coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    fill_color: Optional[Color] = Field(default=None, description="""The fill color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_color: Optional[Color] = Field(default=None, description="""The stroke color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_width: Optional[int] = Field(default=1, description="""The stroke width of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape'], 'ifabsent': 'int(1)'} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Rectangle(Shape):
    """
    A rectangle as defined by x, y coordinates and width, height
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    x_coord: SpaceCoordinate = Field(default=..., description="""The x coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })
    y_coord: SpaceCoordinate = Field(default=..., description="""The y coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })
    width: float = Field(default=..., description="""The width of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Rectangle', 'Ellipse']} })
    height: float = Field(default=..., description="""The height of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Rectangle', 'Ellipse']} })
    z_coord: Optional[SpaceCoordinate] = Field(default=None, description="""The z coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    c_coord: Optional[ChannelCoordinate] = Field(default=None, description="""The c coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    t_coord: Optional[TimeCoordinate] = Field(default=None, description="""The t coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    fill_color: Optional[Color] = Field(default=None, description="""The fill color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_color: Optional[Color] = Field(default=None, description="""The stroke color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_width: Optional[int] = Field(default=1, description="""The stroke width of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape'], 'ifabsent': 'int(1)'} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Ellipse(Shape):
    """
    An ellipse as defined by x, y coordinates and x and y radii
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    x_coord: SpaceCoordinate = Field(default=..., description="""The x coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })
    y_coord: SpaceCoordinate = Field(default=..., description="""The y coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })
    width: float = Field(default=..., description="""The width of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Rectangle', 'Ellipse']} })
    height: float = Field(default=..., description="""The height of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Rectangle', 'Ellipse']} })
    z_coord: Optional[SpaceCoordinate] = Field(default=None, description="""The z coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    c_coord: Optional[ChannelCoordinate] = Field(default=None, description="""The c coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    t_coord: Optional[TimeCoordinate] = Field(default=None, description="""The t coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    fill_color: Optional[Color] = Field(default=None, description="""The fill color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_color: Optional[Color] = Field(default=None, description="""The stroke color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_width: Optional[int] = Field(default=1, description="""The stroke width of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape'], 'ifabsent': 'int(1)'} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Polygon(Shape):
    """
    A polygon as defined by a series of vertexes and a boolean to indicate if closed or not
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    vertexes: list[Vertex] = Field(default=..., description="""A list of vertexes defining the polygon""", json_schema_extra = { "linkml_meta": {'domain_of': ['Polygon']} })
    is_open: bool = Field(default=False, description="""Is the polygon open. By default, it is closed (false)""", json_schema_extra = { "linkml_meta": {'domain_of': ['Polygon'], 'ifabsent': 'bool(false)'} })
    z_coord: Optional[SpaceCoordinate] = Field(default=None, description="""The z coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    c_coord: Optional[ChannelCoordinate] = Field(default=None, description="""The c coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    t_coord: Optional[TimeCoordinate] = Field(default=None, description="""The t coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    fill_color: Optional[Color] = Field(default=None, description="""The fill color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_color: Optional[Color] = Field(default=None, description="""The stroke color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_width: Optional[int] = Field(default=1, description="""The stroke width of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape'], 'ifabsent': 'int(1)'} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Vertex(ConfiguredBaseModel):
    """
    A vertex as defined by x and y coordinates
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    x_coord: SpaceCoordinate = Field(default=..., description="""The x coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })
    y_coord: SpaceCoordinate = Field(default=..., description="""The y coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })


class Mask(Shape):
    """
    A mask as defined by a boolean image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi',
         'slot_usage': {'x_coord': {'name': 'x_coord', 'range': 'integer'},
                        'y_coord': {'name': 'y_coord', 'range': 'integer'}}})

    x_coord: int = Field(default=..., description="""The x coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })
    y_coord: int = Field(default=..., description="""The y coordinate of a shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Point', 'Rectangle', 'Ellipse', 'Vertex', 'Mask']} })
    mask: Optional[ImageMask] = Field(default=None, description="""The mask image""", json_schema_extra = { "linkml_meta": {'domain_of': ['Mask']} })
    z_coord: Optional[SpaceCoordinate] = Field(default=None, description="""The z coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    c_coord: Optional[ChannelCoordinate] = Field(default=None, description="""The c coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    t_coord: Optional[TimeCoordinate] = Field(default=None, description="""The t coordinate""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    fill_color: Optional[Color] = Field(default=None, description="""The fill color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_color: Optional[Color] = Field(default=None, description="""The stroke color of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape']} })
    stroke_width: Optional[int] = Field(default=1, description="""The stroke width of the shape""", json_schema_extra = { "linkml_meta": {'domain_of': ['Shape'], 'ifabsent': 'int(1)'} })
    name: str = Field(default=..., description="""The human readable name of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })
    description: Optional[str] = Field(default=None, description="""A human readable description of an entity""", json_schema_extra = { "linkml_meta": {'domain_of': ['NamedObject']} })


class Color(ConfiguredBaseModel):
    """
    A color as defined by RGB values and an optional alpha value
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/limi'})

    r_value: int = Field(default=128, description="""The red value of the color""", ge=0, le=255, json_schema_extra = { "linkml_meta": {'domain_of': ['Color'], 'ifabsent': 'int(128)'} })
    g_value: int = Field(default=128, description="""The green value of the color""", ge=0, le=255, json_schema_extra = { "linkml_meta": {'domain_of': ['Color'], 'ifabsent': 'int(128)'} })
    b_value: int = Field(default=128, description="""The blue value of the color""", ge=0, le=255, json_schema_extra = { "linkml_meta": {'domain_of': ['Color'], 'ifabsent': 'int(128)'} })
    alpha_value: Optional[int] = Field(default=255, description="""The alpha value of the color (optional)""", ge=0, le=255, json_schema_extra = { "linkml_meta": {'domain_of': ['Color'], 'ifabsent': 'int(255)'} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
HasSampleMixin.model_rebuild()
HasInputParametersMixin.model_rebuild()
MetricsInputData.model_rebuild()
MetricsInputParameters.model_rebuild()
MetricsOutput.model_rebuild()
CentersOfMass.model_rebuild()
CentersGeometric.model_rebuild()
CentersFitted.model_rebuild()
CentersMaxIntensity.model_rebuild()
ProfilesIntensity.model_rebuild()
RoiMeasurements.model_rebuild()
MeasurementsSeries.model_rebuild()
Measurement.model_rebuild()
TotalBeadCount.model_rebuild()
ConsideredValidCount.model_rebuild()
ConsideredLateralEdgeCount.model_rebuild()
ConsideredSelfProximityCount.model_rebuild()
ConsideredAxialEdgeCount.model_rebuild()
ConsideredOutlierCount.model_rebuild()
HasImage.model_rebuild()
HasChannel.model_rebuild()
HasMeasuringInstrument.model_rebuild()
HasMeasuredDevice.model_rebuild()
FieldIlluminationInputData.model_rebuild()
FieldIlluminationInputParameters.model_rebuild()
FieldIlluminationOutput.model_rebuild()
FieldIlluminationMeasurements.model_rebuild()
CenterRegionIntensityFraction.model_rebuild()
CenterRegionAreaFraction.model_rebuild()
CenterOfMassY.model_rebuild()
CenterOfMassYRelative.model_rebuild()
CenterOfMassX.model_rebuild()
CenterOfMassXRelative.model_rebuild()
CenterOfMassDistanceRelative.model_rebuild()
CenterGeometricY.model_rebuild()
CenterGeometricYRelative.model_rebuild()
CenterGeometricX.model_rebuild()
CenterGeometricXRelative.model_rebuild()
CenterGeometricDistanceRelative.model_rebuild()
CenterFittedY.model_rebuild()
CenterFittedYRelative.model_rebuild()
CenterFittedX.model_rebuild()
CenterFittedXRelative.model_rebuild()
CenterFittedDistanceRelative.model_rebuild()
MaxIntensity.model_rebuild()
MaxMinIntensityRatio.model_rebuild()
MeanCornerIntensityRatio.model_rebuild()
MinCornerIntensityRatio.model_rebuild()
MaxIntensityPosY.model_rebuild()
MaxIntensityPosYRelative.model_rebuild()
MaxIntensityPosX.model_rebuild()
MaxIntensityPosXRelative.model_rebuild()
MaxIntensityDistanceRelative.model_rebuild()
TopLeftIntensityMean.model_rebuild()
TopLeftIntensityRatio.model_rebuild()
TopCenterIntensityMean.model_rebuild()
TopCenterIntensityRatio.model_rebuild()
TopRightIntensityMean.model_rebuild()
TopRightIntensityRatio.model_rebuild()
MiddleLeftIntensityMean.model_rebuild()
MiddleLeftIntensityRatio.model_rebuild()
MiddleCenterIntensityMean.model_rebuild()
MiddleCenterIntensityRatio.model_rebuild()
MiddleRightIntensityMean.model_rebuild()
MiddleRightIntensityRatio.model_rebuild()
BottomLeftIntensityMean.model_rebuild()
BottomLeftIntensityRatio.model_rebuild()
BottomCenterIntensityMean.model_rebuild()
BottomCenterIntensityRatio.model_rebuild()
BottomRightIntensityMean.model_rebuild()
BottomRightIntensityRatio.model_rebuild()
PSFBeadsInputData.model_rebuild()
PSFBeadsInputParameters.model_rebuild()
PSFBeadsOutput.model_rebuild()
PSFBeadsMeasurement.model_rebuild()
ConsideredIntensityStdOutlierCount.model_rebuild()
ConsideredBadFitAiryZCount.model_rebuild()
ConsideredBadFitAiryYCount.model_rebuild()
ConsideredBadFitAiryXCount.model_rebuild()
ConsideredBadFitGaussianZCount.model_rebuild()
ConsideredBadFitGaussianYCount.model_rebuild()
ConsideredBadFitGaussianXCount.model_rebuild()
IntensityIntegratedMean.model_rebuild()
IntensityIntegratedMedian.model_rebuild()
IntensityMaxMean.model_rebuild()
IntensityMaxMedian.model_rebuild()
IntensityMinMean.model_rebuild()
IntensityMinMedian.model_rebuild()
IntensityStdMean.model_rebuild()
IntensityStdMedian.model_rebuild()
FitAiryR2ZMean.model_rebuild()
FitAiryR2ZMedian.model_rebuild()
FitAiryR2YMean.model_rebuild()
FitAiryR2YMedian.model_rebuild()
FitAiryR2XMean.model_rebuild()
FitAiryR2XMedian.model_rebuild()
FitGaussianR2ZMean.model_rebuild()
FitGaussianR2ZMedian.model_rebuild()
FitGaussianR2YMean.model_rebuild()
FitGaussianR2YMedian.model_rebuild()
FitGaussianR2XMean.model_rebuild()
FitGaussianR2XMedian.model_rebuild()
FwhmPixelZMean.model_rebuild()
FwhmPixelZMedian.model_rebuild()
FwhmPixelYMean.model_rebuild()
FwhmPixelYMedian.model_rebuild()
FwhmPixelXMean.model_rebuild()
FwhmPixelXMedian.model_rebuild()
FwhmMicronZMean.model_rebuild()
FwhmMicronZMedian.model_rebuild()
FwhmMicronYMean.model_rebuild()
FwhmMicronYMedian.model_rebuild()
FwhmMicronXMean.model_rebuild()
FwhmMicronXMedian.model_rebuild()
FwhmLateralAsymmetryRatioMean.model_rebuild()
FwhmLateralAsymmetryRatioMedian.model_rebuild()
FwhmAxialAsymmetryRatioMean.model_rebuild()
FwhmAxialAsymmetryRatioMedian.model_rebuild()
AverageBeadFitAiryR2Z.model_rebuild()
AverageBeadFitAiryR2Y.model_rebuild()
AverageBeadFitAiryR2X.model_rebuild()
AverageBeadFitGaussianR2Z.model_rebuild()
AverageBeadFitGaussianR2Y.model_rebuild()
AverageBeadFitGaussianR2X.model_rebuild()
AverageBeadFwhmPixelZ.model_rebuild()
AverageBeadFwhmPixelY.model_rebuild()
AverageBeadFwhmPixelX.model_rebuild()
AverageBeadFwhmMicronZ.model_rebuild()
AverageBeadFwhmMicronY.model_rebuild()
AverageBeadFwhmMicronX.model_rebuild()
AverageBeadFwhmLateralAsymmetryRatio.model_rebuild()
AverageBeadFwhmAxialAsymmetryRatio.model_rebuild()
AverageBeadIntensityIntegrated.model_rebuild()
AverageBeadIntensityMax.model_rebuild()
AverageBeadIntensityMin.model_rebuild()
CoRegistrationInputData.model_rebuild()
CoRegistrationInputParameters.model_rebuild()
CoRegistrationOutput.model_rebuild()
CoRegistrationMeasurement.model_rebuild()
TranslationAbsMeanX.model_rebuild()
TranslationAbsMedianX.model_rebuild()
TranslationAbsMeanY.model_rebuild()
TranslationAbsMedianY.model_rebuild()
TranslationAbsMeanZ.model_rebuild()
TranslationAbsMedianZ.model_rebuild()
DistanceMean3D.model_rebuild()
DistanceMedian3D.model_rebuild()
RotationMeanZ.model_rebuild()
LightSourcePowerInputData.model_rebuild()
LightSourcePowerInputParameters.model_rebuild()
LightSourcePowerOutput.model_rebuild()
LightSourcePowerMeasurement.model_rebuild()
PowerMeasurement.model_rebuild()
NrOfMeasurements.model_rebuild()
PowerMeanMw.model_rebuild()
PowerMedianMw.model_rebuild()
PowerStdMw.model_rebuild()
PowerMinMw.model_rebuild()
PowerMaxMw.model_rebuild()
PowerLinearityStartDatetime.model_rebuild()
PowerLinearityEndDatetime.model_rebuild()
PowerLinearitySlope.model_rebuild()
PowerLinearityIntercept.model_rebuild()
PowerLinearityCoefficientOfDetermination.model_rebuild()
PowerLinearityPValue.model_rebuild()
PowerLinearityStdErr.model_rebuild()
ShortTermPowerStabilityStartDatetime.model_rebuild()
ShortTermPowerStabilityEndDatetime.model_rebuild()
ShortTermPowerStability.model_rebuild()
LongTermPowerStabilityStartDatetime.model_rebuild()
LongTermPowerStabilityEndDatetime.model_rebuild()
LongTermPowerStability.model_rebuild()
StageDriftInputData.model_rebuild()
StageDriftInputParameters.model_rebuild()
StageDriftOutput.model_rebuild()
StageDriftMeasurement.model_rebuild()
StabilizationTimePointX.model_rebuild()
StabilizationTimePointY.model_rebuild()
StabilizationTimePointZ.model_rebuild()
StabilizationTimePoint3D.model_rebuild()
RelativePositionPixelXMean.model_rebuild()
RelativePositionPixelXMedian.model_rebuild()
RelativePositionPixelYMean.model_rebuild()
RelativePositionPixelYMedian.model_rebuild()
RelativePositionPixelZMean.model_rebuild()
RelativePositionPixelZMedian.model_rebuild()
RelativePositionMicronXMean.model_rebuild()
RelativePositionMicronXMedian.model_rebuild()
RelativePositionMicronYMean.model_rebuild()
RelativePositionMicronYMedian.model_rebuild()
RelativePositionMicronZMean.model_rebuild()
RelativePositionMicronZMedian.model_rebuild()
DisplacementPixelXMean.model_rebuild()
DisplacementPixelXMedian.model_rebuild()
DisplacementPixelYMean.model_rebuild()
DisplacementPixelYMedian.model_rebuild()
DisplacementPixelZMean.model_rebuild()
DisplacementPixelZMedian.model_rebuild()
DisplacementMicronXMean.model_rebuild()
DisplacementMicronXMedian.model_rebuild()
DisplacementMicronYMean.model_rebuild()
DisplacementMicronYMedian.model_rebuild()
DisplacementMicronZMean.model_rebuild()
DisplacementMicronZMedian.model_rebuild()
DisplacementMicron3DMean.model_rebuild()
DisplacementMicron3DMedian.model_rebuild()
VelocityMicronPerSecXMean.model_rebuild()
VelocityMicronPerSecXMedian.model_rebuild()
VelocityMicronPerSecYMean.model_rebuild()
VelocityMicronPerSecYMedian.model_rebuild()
VelocityMicronPerSecZMean.model_rebuild()
VelocityMicronPerSecZMedian.model_rebuild()
VelocityMicronPerSec3DMean.model_rebuild()
VelocityMicronPerSec3DMedian.model_rebuild()
MsdSlopePixelX.model_rebuild()
MsdSlopePixelY.model_rebuild()
MsdSlopePixelZ.model_rebuild()
MsdSlopeMicronX.model_rebuild()
MsdSlopeMicronY.model_rebuild()
MsdSlopeMicronZ.model_rebuild()
MsdSlopeMicron3D.model_rebuild()
MsdInterceptPixelX.model_rebuild()
MsdInterceptPixelY.model_rebuild()
MsdInterceptPixelZ.model_rebuild()
MsdInterceptMicronX.model_rebuild()
MsdInterceptMicronY.model_rebuild()
MsdInterceptMicronZ.model_rebuild()
MsdInterceptMicron3D.model_rebuild()
MsdR2X.model_rebuild()
MsdR2Y.model_rebuild()
MsdR2Z.model_rebuild()
MsdR23D.model_rebuild()
UserExperimentInputData.model_rebuild()
UserExperimentInputParameters.model_rebuild()
UserExperimentOutput.model_rebuild()
UserExperimentMeasurement.model_rebuild()
VariationCoefficient.model_rebuild()
SaturatedChannels.model_rebuild()
NamedObject.model_rebuild()
DataReference.model_rebuild()
HasDataReference.model_rebuild()
MetricsObject.model_rebuild()
Comment.model_rebuild()
MetricsDatasetCollection.model_rebuild()
HarmonizedMetricsDatasetCollection.model_rebuild()
MetricsDataset.model_rebuild()
Table.model_rebuild()
FieldIlluminationDataset.model_rebuild()
PSFBeadsDataset.model_rebuild()
CoRegistrationDataset.model_rebuild()
LightSourcePowerDataset.model_rebuild()
StageDriftDataset.model_rebuild()
UserExperimentDataset.model_rebuild()
MicroscopeCollection.model_rebuild()
Device.model_rebuild()
LightSource.model_rebuild()
Instrument.model_rebuild()
PowerMeter.model_rebuild()
Microscope.model_rebuild()
Sample.model_rebuild()
HomogeneousField.model_rebuild()
FluorescentHomogeneousThickField.model_rebuild()
FluorescentHomogeneousThinField.model_rebuild()
FLuorescentBeads.model_rebuild()
MultiWavelengthBeads.model_rebuild()
PSFBeads.model_rebuild()
NonPSFBeads.model_rebuild()
UserExperiment.model_rebuild()
LightSourcePower.model_rebuild()
Protocol.model_rebuild()
Experimenter.model_rebuild()
Image.model_rebuild()
ImageMask.model_rebuild()
OrthogonalImage.model_rebuild()
ChannelSeries.model_rebuild()
Channel.model_rebuild()
TimeSeries.model_rebuild()
Column.model_rebuild()
SpaceCoordinate.model_rebuild()
TimeCoordinate.model_rebuild()
ChannelCoordinate.model_rebuild()
Roi.model_rebuild()
Shape.model_rebuild()
Point.model_rebuild()
Line.model_rebuild()
Rectangle.model_rebuild()
Ellipse.model_rebuild()
Polygon.model_rebuild()
Vertex.model_rebuild()
Mask.model_rebuild()
Color.model_rebuild()
