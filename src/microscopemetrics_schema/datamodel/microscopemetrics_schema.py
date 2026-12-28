# Auto generated from microscopemetrics_schema.yaml by pythongen.py version: 0.0.1
# Generation date: 2026-12-28T09:29:47
# Schema: microscopemetrics-schema
#
# id: https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema
# description: A schema for microscope-metrics, a python package for microscope QC
# license: GNU GPL v3.0

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Boolean, Datetime, Float, Integer, String
from linkml_runtime.utils.metamodelcore import Bool, XSDDateTime

metamodel_version = "1.11.0"
version = None

# Namespaces
EXAMPLE = CurieNamespace('example', 'http://www.example.org/rdf#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
MICROSCOPEMETRICS_SCHEMA = CurieNamespace('microscopemetrics_schema', 'https://MontpellierRessourcesImagerie.github.io/microscopemetrics-schema/')
DEFAULT_ = MICROSCOPEMETRICS_SCHEMA


# Types

# Class references
class NamedObjectName(extended_str):
    pass


class MetricsObjectName(NamedObjectName):
    pass


class CommentName(MetricsObjectName):
    pass


class MetricsDatasetCollectionName(MetricsObjectName):
    pass


class HarmonizedMetricsDatasetCollectionName(MetricsDatasetCollectionName):
    pass


class MetricsDatasetName(MetricsObjectName):
    pass


class TableName(MetricsObjectName):
    pass


class FieldIlluminationDatasetName(MetricsDatasetName):
    pass


class PSFBeadsDatasetName(MetricsDatasetName):
    pass


class CoRegistrationDatasetName(MetricsDatasetName):
    pass


class LightSourcePowerDatasetName(MetricsDatasetName):
    pass


class StageDriftDatasetName(MetricsDatasetName):
    pass


class UserExperimentDatasetName(MetricsDatasetName):
    pass


class DeviceName(NamedObjectName):
    pass


class LightSourceName(DeviceName):
    pass


class InstrumentName(DeviceName):
    pass


class PowerMeterName(InstrumentName):
    pass


class MicroscopeName(InstrumentName):
    pass


class SampleName(NamedObjectName):
    pass


class HomogeneousFieldName(SampleName):
    pass


class FluorescentHomogeneousThickFieldName(HomogeneousFieldName):
    pass


class FluorescentHomogeneousThinFieldName(HomogeneousFieldName):
    pass


class FLuorescentBeadsName(SampleName):
    pass


class MultiWavelengthBeadsName(FLuorescentBeadsName):
    pass


class PSFBeadsName(FLuorescentBeadsName):
    pass


class NonPSFBeadsName(FLuorescentBeadsName):
    pass


class LightSourcePowerName(SampleName):
    pass


class UserExperimentName(SampleName):
    pass


class ProtocolName(NamedObjectName):
    pass


class ExperimenterName(NamedObjectName):
    pass


class ImageName(NamedObjectName):
    pass


class ImageMaskName(ImageName):
    pass


class OrthogonalImageName(ImageName):
    pass


class ChannelName(NamedObjectName):
    pass


class ColumnName(NamedObjectName):
    pass


class RoiName(NamedObjectName):
    pass


class ShapeName(NamedObjectName):
    pass


class PointName(ShapeName):
    pass


class LineName(ShapeName):
    pass


class RectangleName(ShapeName):
    pass


class EllipseName(ShapeName):
    pass


class PolygonName(ShapeName):
    pass


class MaskName(ShapeName):
    pass


@dataclass(repr=False)
class HasSampleMixin(YAMLRoot):
    """
    A mixin for objects that have a sample.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/HasSampleMixin"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/HasSampleMixin"
    class_name: ClassVar[str] = "HasSampleMixin"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasSampleMixin

    sample: Optional[Union[str, SampleName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.sample is not None and not isinstance(self.sample, SampleName):
            self.sample = SampleName(self.sample)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HasInputParametersMixin(YAMLRoot):
    """
    A mixin for objects that have input parameters.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/HasInputParametersMixin"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/HasInputParametersMixin"
    class_name: ClassVar[str] = "HasInputParametersMixin"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasInputParametersMixin

    input_parameters: Optional[Union[dict, "MetaObject"]] = None

class MetricsInputData(YAMLRoot):
    """
    An abstract class for analysis input data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/MetricsInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/MetricsInputData"
    class_name: ClassVar[str] = "MetricsInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MetricsInputData


class MetricsInputParameters(YAMLRoot):
    """
    An abstract class for analysis inputs parameters
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/MetricsInputParameters"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/MetricsInputParameters"
    class_name: ClassVar[str] = "MetricsInputParameters"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MetricsInputParameters


@dataclass(repr=False)
class MetricsOutput(YAMLRoot):
    """
    An abstract class for analysis outputs
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/MetricsOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/MetricsOutput"
    class_name: ClassVar[str] = "MetricsOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MetricsOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    validated: Union[bool, Bool] = False
    processing_entity: Optional[Union[str, list[str]]] = empty_list()
    processing_log: Optional[str] = None
    warnings: Optional[Union[str, list[str]]] = empty_list()
    errors: Optional[Union[str, list[str]]] = empty_list()
    validation_datetime: Optional[Union[str, XSDDateTime]] = None
    measurements: Optional[Union[Union[dict, "MeasurementsSeries"], list[Union[dict, "MeasurementsSeries"]]]] = empty_list()
    comment: Optional[Union[str, CommentName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.processing_application):
            self.MissingRequiredField("processing_application")
        if not isinstance(self.processing_application, list):
            self.processing_application = [self.processing_application] if self.processing_application is not None else []
        self.processing_application = [v if isinstance(v, str) else str(v) for v in self.processing_application]

        if self._is_empty(self.processing_version):
            self.MissingRequiredField("processing_version")
        if not isinstance(self.processing_version, list):
            self.processing_version = [self.processing_version] if self.processing_version is not None else []
        self.processing_version = [v if isinstance(v, str) else str(v) for v in self.processing_version]

        if self._is_empty(self.processing_datetime):
            self.MissingRequiredField("processing_datetime")
        if not isinstance(self.processing_datetime, XSDDateTime):
            self.processing_datetime = XSDDateTime(self.processing_datetime)

        if self._is_empty(self.validated):
            self.MissingRequiredField("validated")
        if not isinstance(self.validated, Bool):
            self.validated = Bool(self.validated)

        if not isinstance(self.processing_entity, list):
            self.processing_entity = [self.processing_entity] if self.processing_entity is not None else []
        self.processing_entity = [v if isinstance(v, str) else str(v) for v in self.processing_entity]

        if self.processing_log is not None and not isinstance(self.processing_log, str):
            self.processing_log = str(self.processing_log)

        if not isinstance(self.warnings, list):
            self.warnings = [self.warnings] if self.warnings is not None else []
        self.warnings = [v if isinstance(v, str) else str(v) for v in self.warnings]

        if not isinstance(self.errors, list):
            self.errors = [self.errors] if self.errors is not None else []
        self.errors = [v if isinstance(v, str) else str(v) for v in self.errors]

        if self.validation_datetime is not None and not isinstance(self.validation_datetime, XSDDateTime):
            self.validation_datetime = XSDDateTime(self.validation_datetime)

        if not isinstance(self.measurements, list):
            self.measurements = [self.measurements] if self.measurements is not None else []
        self.measurements = [v if isinstance(v, MeasurementsSeries) else MeasurementsSeries(**as_dict(v)) for v in self.measurements]

        if self.comment is not None and not isinstance(self.comment, CommentName):
            self.comment = CommentName(self.comment)

        super().__post_init__(**kwargs)


class CentersOfMass(YAMLRoot):
    """
    The center of mass of detected objects. Intended to be used with ROIs.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/CentersOfMass"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/CentersOfMass"
    class_name: ClassVar[str] = "CentersOfMass"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CentersOfMass


class CentersGeometric(YAMLRoot):
    """
    The geometric center of detected objects. Intended to be used with ROIs.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/CentersGeometric"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/CentersGeometric"
    class_name: ClassVar[str] = "CentersGeometric"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CentersGeometric


class CentersFitted(YAMLRoot):
    """
    The fitted center of detected objects. Intended to be used with ROIs.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/CentersFitted"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/CentersFitted"
    class_name: ClassVar[str] = "CentersFitted"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CentersFitted


class CentersMaxIntensity(YAMLRoot):
    """
    The position of maximum intensity of detected objects. Intended to be used with ROIs.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/CentersMaxIntensity"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/CentersMaxIntensity"
    class_name: ClassVar[str] = "CentersMaxIntensity"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CentersMaxIntensity


@dataclass(repr=False)
class ProfilesIntensity(YAMLRoot):
    """
    Profiles computed on the image. Intended to be used with ROIs.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/ProfilesIntensity"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/ProfilesIntensity"
    class_name: ClassVar[str] = "ProfilesIntensity"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ProfilesIntensity

    intensity_profiles_table: Optional[Union[str, TableName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.intensity_profiles_table is not None and not isinstance(self.intensity_profiles_table, TableName):
            self.intensity_profiles_table = TableName(self.intensity_profiles_table)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RoiMeasurements(YAMLRoot):
    """
    Measurements computed on the ROIs of an image. Intended to be used with ROIs.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/RoiMeasurements"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/RoiMeasurements"
    class_name: ClassVar[str] = "RoiMeasurements"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RoiMeasurements

    measurements_table: Optional[Union[str, TableName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.measurements_table is not None and not isinstance(self.measurements_table, TableName):
            self.measurements_table = TableName(self.measurements_table)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MeasurementsSeries(YAMLRoot):
    """
    A series of Measurements sharing the same conditional origin
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/MeasurementsSeries"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/MeasurementsSeries"
    class_name: ClassVar[str] = "MeasurementsSeries"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MeasurementsSeries

    measurements: Union[Union[dict, "Measurement"], list[Union[dict, "Measurement"]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.measurements):
            self.MissingRequiredField("measurements")
        self._normalize_inlined_as_list(slot_name="measurements", slot_type=Measurement, key_name="value", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Measurement(YAMLRoot):
    """
    A derived measurement taken in a metrics dataset
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/Measurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/Measurement"
    class_name: ClassVar[str] = "Measurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Measurement

    value: float = None
    error: Optional[float] = None
    domain: Optional[Union[str, "DomainEnum"]] = None
    dimension: Optional[Union[str, "DimensionEnum"]] = None
    aggregation_method: Optional[Union[str, "AggregationMethodEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        if self.error is not None and not isinstance(self.error, float):
            self.error = float(self.error)

        if self.domain is not None and not isinstance(self.domain, DomainEnum):
            self.domain = DomainEnum(self.domain)

        if self.dimension is not None and not isinstance(self.dimension, DimensionEnum):
            self.dimension = DimensionEnum(self.dimension)

        if self.aggregation_method is not None and not isinstance(self.aggregation_method, AggregationMethodEnum):
            self.aggregation_method = AggregationMethodEnum(self.aggregation_method)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TotalBeadCount(Measurement):
    """
    Total number of beads detected in the measurement series.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/TotalBeadCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/TotalBeadCount"
    class_name: ClassVar[str] = "TotalBeadCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TotalBeadCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredValidCount(Measurement):
    """
    Number of beads analyzed in the measurement series.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/ConsideredValidCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/ConsideredValidCount"
    class_name: ClassVar[str] = "ConsideredValidCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredValidCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredLateralEdgeCount(Measurement):
    """
    Number of beads considered for being too close to the edge of the image in the measurement series.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/ConsideredLateralEdgeCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/ConsideredLateralEdgeCount"
    class_name: ClassVar[str] = "ConsideredLateralEdgeCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredLateralEdgeCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredSelfProximityCount(Measurement):
    """
    Number of beads considered for being too close to another bead in the measurement series.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/ConsideredSelfProximityCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/ConsideredSelfProximityCount"
    class_name: ClassVar[str] = "ConsideredSelfProximityCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredSelfProximityCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredAxialEdgeCount(Measurement):
    """
    Number of beads considered as being too close to the top and or bottom of the image. These beads are not
    considered for the z axis FWHM measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/ConsideredAxialEdgeCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/ConsideredAxialEdgeCount"
    class_name: ClassVar[str] = "ConsideredAxialEdgeCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredAxialEdgeCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredOutlierCount(Measurement):
    """
    Number of beads considered as outliers in the measurement series.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/ConsideredOutlierCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/ConsideredOutlierCount"
    class_name: ClassVar[str] = "ConsideredOutlierCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredOutlierCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HasImage(YAMLRoot):
    """
    Mixin for measurements that are associated with an image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/HasImage"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/HasImage"
    class_name: ClassVar[str] = "HasImage"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasImage

    image_name: Optional[str] = None
    image_id: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.image_name is not None and not isinstance(self.image_name, str):
            self.image_name = str(self.image_name)

        if self.image_id is not None and not isinstance(self.image_id, str):
            self.image_id = str(self.image_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HasChannel(YAMLRoot):
    """
    Mixin for measurements that are associated with a channel
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/HasChannel"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/HasChannel"
    class_name: ClassVar[str] = "HasChannel"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasChannel

    channel_name: str = None
    channel_nr: int = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.channel_name):
            self.MissingRequiredField("channel_name")
        if not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self._is_empty(self.channel_nr):
            self.MissingRequiredField("channel_nr")
        if not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HasMeasuringInstrument(YAMLRoot):
    """
    Mixin for measurements that are associated with a measuring instrument
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/HasMeasuringInstrument"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/HasMeasuringInstrument"
    class_name: ClassVar[str] = "HasMeasuringInstrument"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasMeasuringInstrument

    measuring_instrument: Union[str, InstrumentName] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.measuring_instrument):
            self.MissingRequiredField("measuring_instrument")
        if not isinstance(self.measuring_instrument, InstrumentName):
            self.measuring_instrument = InstrumentName(self.measuring_instrument)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HasMeasuredDevice(YAMLRoot):
    """
    Mixin for measurements that are associated with a measured device
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/HasMeasuredDevice"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/HasMeasuredDevice"
    class_name: ClassVar[str] = "HasMeasuredDevice"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasMeasuredDevice

    measured_device: Union[str, DeviceName] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.measured_device):
            self.MissingRequiredField("measured_device")
        if not isinstance(self.measured_device, DeviceName):
            self.measured_device = DeviceName(self.measured_device)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FieldIlluminationInputData(MetricsInputData):
    """
    Input data for field illumination analysis
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/FieldIlluminationInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/FieldIlluminationInputData"
    class_name: ClassVar[str] = "FieldIlluminationInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FieldIlluminationInputData

    field_illumination_images: Union[dict[Union[str, ImageName], Union[dict, "Image"]], list[Union[dict, "Image"]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.field_illumination_images):
            self.MissingRequiredField("field_illumination_images")
        self._normalize_inlined_as_list(slot_name="field_illumination_images", slot_type=Image, key_name="name", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FieldIlluminationInputParameters(MetricsInputParameters):
    """
    Input parameters for field illumination analysis
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/FieldIlluminationInputParameters"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/FieldIlluminationInputParameters"
    class_name: ClassVar[str] = "FieldIlluminationInputParameters"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FieldIlluminationInputParameters

    saturation_threshold: float = 0.01
    corner_fraction: float = 0.1
    sigma: float = 5.0
    bit_depth: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.saturation_threshold):
            self.MissingRequiredField("saturation_threshold")
        if not isinstance(self.saturation_threshold, float):
            self.saturation_threshold = float(self.saturation_threshold)

        if self._is_empty(self.corner_fraction):
            self.MissingRequiredField("corner_fraction")
        if not isinstance(self.corner_fraction, float):
            self.corner_fraction = float(self.corner_fraction)

        if self._is_empty(self.sigma):
            self.MissingRequiredField("sigma")
        if not isinstance(self.sigma, float):
            self.sigma = float(self.sigma)

        if self.bit_depth is not None and not isinstance(self.bit_depth, int):
            self.bit_depth = int(self.bit_depth)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FieldIlluminationOutput(MetricsOutput):
    """
    Output data for field illumination analysis
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/FieldIlluminationOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/FieldIlluminationOutput"
    class_name: ClassVar[str] = "FieldIlluminationOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FieldIlluminationOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    validated: Union[bool, Bool] = False
    intensity_profiles: Optional[Union[dict[Union[str, TableName], Union[dict, "Table"]], list[Union[dict, "Table"]]]] = empty_dict()
    roi_profiles: Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]] = empty_list()
    roi_corners: Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]] = empty_list()
    roi_centers_of_mass: Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]] = empty_list()
    roi_centers_geometric: Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]] = empty_list()
    roi_centers_fitted: Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]] = empty_list()
    roi_centers_max_intensity: Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]] = empty_list()
    roi_center_region: Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="intensity_profiles", slot_type=Table, key_name="name", keyed=True)

        if not isinstance(self.roi_profiles, list):
            self.roi_profiles = [self.roi_profiles] if self.roi_profiles is not None else []
        self.roi_profiles = [v if isinstance(v, RoiName) else RoiName(v) for v in self.roi_profiles]

        if not isinstance(self.roi_corners, list):
            self.roi_corners = [self.roi_corners] if self.roi_corners is not None else []
        self.roi_corners = [v if isinstance(v, RoiName) else RoiName(v) for v in self.roi_corners]

        if not isinstance(self.roi_centers_of_mass, list):
            self.roi_centers_of_mass = [self.roi_centers_of_mass] if self.roi_centers_of_mass is not None else []
        self.roi_centers_of_mass = [v if isinstance(v, RoiName) else RoiName(v) for v in self.roi_centers_of_mass]

        if not isinstance(self.roi_centers_geometric, list):
            self.roi_centers_geometric = [self.roi_centers_geometric] if self.roi_centers_geometric is not None else []
        self.roi_centers_geometric = [v if isinstance(v, RoiName) else RoiName(v) for v in self.roi_centers_geometric]

        if not isinstance(self.roi_centers_fitted, list):
            self.roi_centers_fitted = [self.roi_centers_fitted] if self.roi_centers_fitted is not None else []
        self.roi_centers_fitted = [v if isinstance(v, RoiName) else RoiName(v) for v in self.roi_centers_fitted]

        if not isinstance(self.roi_centers_max_intensity, list):
            self.roi_centers_max_intensity = [self.roi_centers_max_intensity] if self.roi_centers_max_intensity is not None else []
        self.roi_centers_max_intensity = [v if isinstance(v, RoiName) else RoiName(v) for v in self.roi_centers_max_intensity]

        if not isinstance(self.roi_center_region, list):
            self.roi_center_region = [self.roi_center_region] if self.roi_center_region is not None else []
        self.roi_center_region = [v if isinstance(v, RoiName) else RoiName(v) for v in self.roi_center_region]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FieldIlluminationMeasurements(MeasurementsSeries):
    """
    Measurement results for field illumination analysis related to the channel
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/FieldIlluminationMeasurements"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/FieldIlluminationMeasurements"
    class_name: ClassVar[str] = "FieldIlluminationMeasurements"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FieldIlluminationMeasurements

    measurements: Union[Union[dict, Measurement], list[Union[dict, Measurement]]] = None
    channel_name: str = None
    channel_nr: int = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.channel_name):
            self.MissingRequiredField("channel_name")
        if not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self._is_empty(self.channel_nr):
            self.MissingRequiredField("channel_nr")
        if not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterRegionIntensityFraction(Measurement):
    """
    The fraction of the upper intensity range occupied by the center of illumination region. That is, a value of 0.1
    means that the center of illumination occupies the top 10% of the intensity range. microscope-metrics tries to
    adapt the threshold of this intensity so that the area occupied is not too large. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterRegionIntensityFraction"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterRegionIntensityFraction"
    class_name: ClassVar[str] = "CenterRegionIntensityFraction"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterRegionIntensityFraction

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterRegionAreaFraction(Measurement):
    """
    The fraction of the area occupied by the center of illumination region. If the centre upper intensity fraction is
    0.1, that means that the center of illumination occupies 10% of the area of the image. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterRegionAreaFraction"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterRegionAreaFraction"
    class_name: ClassVar[str] = "CenterRegionAreaFraction"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterRegionAreaFraction

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterOfMassY(Measurement):
    """
    The y coordinate of the center of mass of the center of illumination region. In pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterOfMassY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterOfMassY"
    class_name: ClassVar[str] = "CenterOfMassY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterOfMassY

    value: float = None

@dataclass(repr=False)
class CenterOfMassYRelative(Measurement):
    """
    The relative y position of the center of mass of the center of illumination region. Relative to the image size
    along that axis. -1.0 is upper edge, 0.0 is center and 1.0 is lower edge. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterOfMassYRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterOfMassYRelative"
    class_name: ClassVar[str] = "CenterOfMassYRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterOfMassYRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterOfMassX(Measurement):
    """
    The x coordinate of the center of mass of the center of illumination region. In pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterOfMassX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterOfMassX"
    class_name: ClassVar[str] = "CenterOfMassX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterOfMassX

    value: float = None

@dataclass(repr=False)
class CenterOfMassXRelative(Measurement):
    """
    The relative x position of the center of mass of the center of illumination region. Relative to the image size
    along that axis. -1.0 is left edge, 0.0 is center and 1.0 is right edge. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterOfMassXRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterOfMassXRelative"
    class_name: ClassVar[str] = "CenterOfMassXRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterOfMassXRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterOfMassDistanceRelative(Measurement):
    """
    The relative distance of the centers of mass to the center of the image. Relative to the distance to an image
    edge. 1.0 is centered, 0.0 is at the lateral edge. Negative values when center is towards the corner of the image.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterOfMassDistanceRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterOfMassDistanceRelative"
    class_name: ClassVar[str] = "CenterOfMassDistanceRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterOfMassDistanceRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterGeometricY(Measurement):
    """
    The y coordinate of the geometric center of the center of illumination region. In pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterGeometricY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterGeometricY"
    class_name: ClassVar[str] = "CenterGeometricY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterGeometricY

    value: float = None

@dataclass(repr=False)
class CenterGeometricYRelative(Measurement):
    """
    The relative y position of the geometric center of the center of illumination region. Relative to the image size
    along that axis. -1.0 is upper edge, 0.0 is center and 1.0 is lower edge. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterGeometricYRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterGeometricYRelative"
    class_name: ClassVar[str] = "CenterGeometricYRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterGeometricYRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterGeometricX(Measurement):
    """
    The x coordinate of the geometric center of the center of illumination region. In pixels
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterGeometricX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterGeometricX"
    class_name: ClassVar[str] = "CenterGeometricX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterGeometricX

    value: float = None

@dataclass(repr=False)
class CenterGeometricXRelative(Measurement):
    """
    The relative x position of the geometric center of the center of illumination region. Relative to the image size
    along that axis. -1.0 is left edge, 0.0 is center and 1.0 is right edge.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterGeometricXRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterGeometricXRelative"
    class_name: ClassVar[str] = "CenterGeometricXRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterGeometricXRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterGeometricDistanceRelative(Measurement):
    """
    The relative distance of the geometric center to the center of the image. Relative to the distance to an image
    edge. 1.0 is centered, 0.0 is at the lateral edge. Negative values when center is towards the corner of the image.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterGeometricDistanceRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterGeometricDistanceRelative"
    class_name: ClassVar[str] = "CenterGeometricDistanceRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterGeometricDistanceRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterFittedY(Measurement):
    """
    The y coordinate of the fitted center of illumination. In pixels
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterFittedY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterFittedY"
    class_name: ClassVar[str] = "CenterFittedY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterFittedY

    value: float = None

@dataclass(repr=False)
class CenterFittedYRelative(Measurement):
    """
    The relative y position of the fitted center of illumination. Relative to the image size along that axis. -1.0 is
    upper edge, 0.0 is center and 1.0 is lower edge.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterFittedYRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterFittedYRelative"
    class_name: ClassVar[str] = "CenterFittedYRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterFittedYRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterFittedX(Measurement):
    """
    The x coordinate of the fitted center of illumination. In pixels
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterFittedX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterFittedX"
    class_name: ClassVar[str] = "CenterFittedX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterFittedX

    value: float = None

@dataclass(repr=False)
class CenterFittedXRelative(Measurement):
    """
    The relative x position of the fitted center of illumination. Relative to the image size along that axis. -1.0 is
    left edge, 0.0 is center and 1.0 is right edge.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterFittedXRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterFittedXRelative"
    class_name: ClassVar[str] = "CenterFittedXRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterFittedXRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterFittedDistanceRelative(Measurement):
    """
    The relative distance of the fitted center of illumination to the center of the image. Relative to the distance to
    an image edge. 1.0 is centered, 0.0 is at the lateral edge. Negative values when center is towards the corner of
    the image.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterFittedDistanceRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterFittedDistanceRelative"
    class_name: ClassVar[str] = "CenterFittedDistanceRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterFittedDistanceRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MaxIntensity(Measurement):
    """
    The maximum intensity of the center of illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxIntensity"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxIntensity"
    class_name: ClassVar[str] = "MaxIntensity"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxIntensity

    value: float = None

@dataclass(repr=False)
class MaxMinIntensityRatio(Measurement):
    """
    The intensity ratio between the maximum and minimum intensity (min_int/max_int).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxMinIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxMinIntensityRatio"
    class_name: ClassVar[str] = "MaxMinIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxMinIntensityRatio

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MeanCornerIntensityRatio(Measurement):
    """
    The intensity ratio between the center of illumination and the mean of all four corners.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MeanCornerIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MeanCornerIntensityRatio"
    class_name: ClassVar[str] = "MeanCornerIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MeanCornerIntensityRatio

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MinCornerIntensityRatio(Measurement):
    """
    The intensity ratio between the center of illumination and the lowest intensity corner.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MinCornerIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MinCornerIntensityRatio"
    class_name: ClassVar[str] = "MinCornerIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MinCornerIntensityRatio

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MaxIntensityPosY(Measurement):
    """
    The y coordinate of the maximum intensity of the center of illumination. In pixels
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxIntensityPosY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxIntensityPosY"
    class_name: ClassVar[str] = "MaxIntensityPosY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxIntensityPosY

    value: float = None

@dataclass(repr=False)
class MaxIntensityPosYRelative(Measurement):
    """
    The relative y position of the maximum intensity of the center of illumination. Relative to the image size along
    that axis. -1.0 is upper edge, 0.0 is center and 1.0 is lower edge.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxIntensityPosYRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxIntensityPosYRelative"
    class_name: ClassVar[str] = "MaxIntensityPosYRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxIntensityPosYRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MaxIntensityPosX(Measurement):
    """
    The x coordinate of the maximum intensity of the center of illumination. In pixels
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxIntensityPosX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxIntensityPosX"
    class_name: ClassVar[str] = "MaxIntensityPosX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxIntensityPosX

    value: float = None

@dataclass(repr=False)
class MaxIntensityPosXRelative(Measurement):
    """
    The relative x position of the maximum intensity of the center of illumination. Relative to the image size along
    that axis. -1.0 is left edge, 0.0 is center and 1.0 is right edge.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxIntensityPosXRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxIntensityPosXRelative"
    class_name: ClassVar[str] = "MaxIntensityPosXRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxIntensityPosXRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MaxIntensityDistanceRelative(Measurement):
    """
    The relative distance of the maximum intensity to the center of the image. Relative to the distance to an image
    edge. 1.0 is centered, 0.0 is at the lateral edge. Negative values when center is towards the corner of the image.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxIntensityDistanceRelative"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxIntensityDistanceRelative"
    class_name: ClassVar[str] = "MaxIntensityDistanceRelative"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxIntensityDistanceRelative

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TopLeftIntensityMean(Measurement):
    """
    The mean intensity of the top-left corner of the image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopLeftIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopLeftIntensityMean"
    class_name: ClassVar[str] = "TopLeftIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopLeftIntensityMean

    value: float = None

@dataclass(repr=False)
class TopLeftIntensityRatio(Measurement):
    """
    The mean intensity of the top-left corner of the image divided by the maximum intensity of the center of
    illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopLeftIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopLeftIntensityRatio"
    class_name: ClassVar[str] = "TopLeftIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopLeftIntensityRatio

    value: float = None

@dataclass(repr=False)
class TopCenterIntensityMean(Measurement):
    """
    The mean intensity of the top-center of the image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopCenterIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopCenterIntensityMean"
    class_name: ClassVar[str] = "TopCenterIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopCenterIntensityMean

    value: float = None

@dataclass(repr=False)
class TopCenterIntensityRatio(Measurement):
    """
    The mean intensity of the top-center of the image divided by the maximum intensity of the center of illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopCenterIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopCenterIntensityRatio"
    class_name: ClassVar[str] = "TopCenterIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopCenterIntensityRatio

    value: float = None

@dataclass(repr=False)
class TopRightIntensityMean(Measurement):
    """
    The mean intensity of the top-right corner of the image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopRightIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopRightIntensityMean"
    class_name: ClassVar[str] = "TopRightIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopRightIntensityMean

    value: float = None

@dataclass(repr=False)
class TopRightIntensityRatio(Measurement):
    """
    The mean intensity of the top-right corner of the image divided by the maximum intensity of the center of
    illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopRightIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopRightIntensityRatio"
    class_name: ClassVar[str] = "TopRightIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopRightIntensityRatio

    value: float = None

@dataclass(repr=False)
class MiddleLeftIntensityMean(Measurement):
    """
    The mean intensity of the middle-left of the image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleLeftIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleLeftIntensityMean"
    class_name: ClassVar[str] = "MiddleLeftIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleLeftIntensityMean

    value: float = None

@dataclass(repr=False)
class MiddleLeftIntensityRatio(Measurement):
    """
    The mean intensity of the middle-left of the image divided by the maximum intensity of the center of illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleLeftIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleLeftIntensityRatio"
    class_name: ClassVar[str] = "MiddleLeftIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleLeftIntensityRatio

    value: float = None

@dataclass(repr=False)
class MiddleCenterIntensityMean(Measurement):
    """
    The mean intensity of the middle-center of the image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleCenterIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleCenterIntensityMean"
    class_name: ClassVar[str] = "MiddleCenterIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleCenterIntensityMean

    value: float = None

@dataclass(repr=False)
class MiddleCenterIntensityRatio(Measurement):
    """
    The mean intensity of the middle-center of the image divided by the maximum intensity of the center of illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleCenterIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleCenterIntensityRatio"
    class_name: ClassVar[str] = "MiddleCenterIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleCenterIntensityRatio

    value: float = None

@dataclass(repr=False)
class MiddleRightIntensityMean(Measurement):
    """
    The mean intensity of the middle-right of the image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleRightIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleRightIntensityMean"
    class_name: ClassVar[str] = "MiddleRightIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleRightIntensityMean

    value: float = None

@dataclass(repr=False)
class MiddleRightIntensityRatio(Measurement):
    """
    The mean intensity of the middle-right of the image divided by the maximum intensity of the center of illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleRightIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleRightIntensityRatio"
    class_name: ClassVar[str] = "MiddleRightIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleRightIntensityRatio

    value: float = None

@dataclass(repr=False)
class BottomLeftIntensityMean(Measurement):
    """
    The mean intensity of the bottom-left of the image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomLeftIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomLeftIntensityMean"
    class_name: ClassVar[str] = "BottomLeftIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomLeftIntensityMean

    value: float = None

@dataclass(repr=False)
class BottomLeftIntensityRatio(Measurement):
    """
    The mean intensity of the bottom-left of the image divided by the maximum intensity of the center of illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomLeftIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomLeftIntensityRatio"
    class_name: ClassVar[str] = "BottomLeftIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomLeftIntensityRatio

    value: float = None

@dataclass(repr=False)
class BottomCenterIntensityMean(Measurement):
    """
    The mean intensity of the bottom-center of the image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomCenterIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomCenterIntensityMean"
    class_name: ClassVar[str] = "BottomCenterIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomCenterIntensityMean

    value: float = None

@dataclass(repr=False)
class BottomCenterIntensityRatio(Measurement):
    """
    The mean intensity of the bottom-center of the image divided by the maximum intensity of the center of illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomCenterIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomCenterIntensityRatio"
    class_name: ClassVar[str] = "BottomCenterIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomCenterIntensityRatio

    value: float = None

@dataclass(repr=False)
class BottomRightIntensityMean(Measurement):
    """
    The mean intensity of the bottom-right of the image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomRightIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomRightIntensityMean"
    class_name: ClassVar[str] = "BottomRightIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomRightIntensityMean

    value: float = None

@dataclass(repr=False)
class BottomRightIntensityRatio(Measurement):
    """
    The mean intensity of the bottom-right of the image divided by the maximum intensity of the center of illumination
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomRightIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomRightIntensityRatio"
    class_name: ClassVar[str] = "BottomRightIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomRightIntensityRatio

    value: float = None

@dataclass(repr=False)
class PSFBeadsInputData(MetricsInputData):
    """
    A PSF beads input data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/PSFBeadsInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/PSFBeadsInputData"
    class_name: ClassVar[str] = "PSFBeadsInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PSFBeadsInputData

    psf_beads_images: Union[dict[Union[str, ImageName], Union[dict, "Image"]], list[Union[dict, "Image"]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.psf_beads_images):
            self.MissingRequiredField("psf_beads_images")
        self._normalize_inlined_as_list(slot_name="psf_beads_images", slot_type=Image, key_name="name", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PSFBeadsInputParameters(MetricsInputParameters):
    """
    A PSF beads input parameters
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/PSFBeadsInputParameters"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/PSFBeadsInputParameters"
    class_name: ClassVar[str] = "PSFBeadsInputParameters"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PSFBeadsInputParameters

    min_lateral_distance_px: float = 20
    min_axial_distance_px: float = 20
    sigma_min: float = 1.0
    sigma_max: float = 5.0
    snr_threshold: float = 10.0
    fitting_gaussian_r2_threshold: float = 0.95
    fitting_airy_r2_threshold: float = 0.5
    intensity_robust_z_score_threshold: float = 2.0
    bit_depth: Optional[int] = None
    saturation_threshold: Optional[float] = 0.01

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.min_lateral_distance_px):
            self.MissingRequiredField("min_lateral_distance_px")
        if not isinstance(self.min_lateral_distance_px, float):
            self.min_lateral_distance_px = float(self.min_lateral_distance_px)

        if self._is_empty(self.min_axial_distance_px):
            self.MissingRequiredField("min_axial_distance_px")
        if not isinstance(self.min_axial_distance_px, float):
            self.min_axial_distance_px = float(self.min_axial_distance_px)

        if self._is_empty(self.sigma_min):
            self.MissingRequiredField("sigma_min")
        if not isinstance(self.sigma_min, float):
            self.sigma_min = float(self.sigma_min)

        if self._is_empty(self.sigma_max):
            self.MissingRequiredField("sigma_max")
        if not isinstance(self.sigma_max, float):
            self.sigma_max = float(self.sigma_max)

        if self._is_empty(self.snr_threshold):
            self.MissingRequiredField("snr_threshold")
        if not isinstance(self.snr_threshold, float):
            self.snr_threshold = float(self.snr_threshold)

        if self._is_empty(self.fitting_gaussian_r2_threshold):
            self.MissingRequiredField("fitting_gaussian_r2_threshold")
        if not isinstance(self.fitting_gaussian_r2_threshold, float):
            self.fitting_gaussian_r2_threshold = float(self.fitting_gaussian_r2_threshold)

        if self._is_empty(self.fitting_airy_r2_threshold):
            self.MissingRequiredField("fitting_airy_r2_threshold")
        if not isinstance(self.fitting_airy_r2_threshold, float):
            self.fitting_airy_r2_threshold = float(self.fitting_airy_r2_threshold)

        if self._is_empty(self.intensity_robust_z_score_threshold):
            self.MissingRequiredField("intensity_robust_z_score_threshold")
        if not isinstance(self.intensity_robust_z_score_threshold, float):
            self.intensity_robust_z_score_threshold = float(self.intensity_robust_z_score_threshold)

        if self.bit_depth is not None and not isinstance(self.bit_depth, int):
            self.bit_depth = int(self.bit_depth)

        if self.saturation_threshold is not None and not isinstance(self.saturation_threshold, float):
            self.saturation_threshold = float(self.saturation_threshold)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PSFBeadsOutput(MetricsOutput):
    """
    Output of the PSF beads analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/PSFBeadsOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/PSFBeadsOutput"
    class_name: ClassVar[str] = "PSFBeadsOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PSFBeadsOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    validated: Union[bool, Bool] = False
    analyzed_bead_centers: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_lateral_edge: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_self_proximity: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_axial_edge: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_outlier: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    bead_properties: Optional[Union[str, TableName]] = None
    considered_bead_centers_z_fit_airy_quality: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_y_fit_airy_quality: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_x_fit_airy_quality: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_z_fit_gaussian_quality: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_y_fit_gaussian_quality: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_x_fit_gaussian_quality: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    bead_profiles_z: Optional[Union[dict, "Table"]] = None
    bead_profiles_y: Optional[Union[dict, "Table"]] = None
    bead_profiles_x: Optional[Union[dict, "Table"]] = None
    average_bead: Optional[Union[dict, "Image"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="analyzed_bead_centers", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_lateral_edge", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_self_proximity", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_axial_edge", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_outlier", slot_type=Roi, key_name="name", keyed=True)

        if self.bead_properties is not None and not isinstance(self.bead_properties, TableName):
            self.bead_properties = TableName(self.bead_properties)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_z_fit_airy_quality", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_y_fit_airy_quality", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_x_fit_airy_quality", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_z_fit_gaussian_quality", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_y_fit_gaussian_quality", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_x_fit_gaussian_quality", slot_type=Roi, key_name="name", keyed=True)

        if self.bead_profiles_z is not None and not isinstance(self.bead_profiles_z, Table):
            self.bead_profiles_z = Table(**as_dict(self.bead_profiles_z))

        if self.bead_profiles_y is not None and not isinstance(self.bead_profiles_y, Table):
            self.bead_profiles_y = Table(**as_dict(self.bead_profiles_y))

        if self.bead_profiles_x is not None and not isinstance(self.bead_profiles_x, Table):
            self.bead_profiles_x = Table(**as_dict(self.bead_profiles_x))

        if self.average_bead is not None and not isinstance(self.average_bead, Image):
            self.average_bead = Image(**as_dict(self.average_bead))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PSFBeadsMeasurement(MeasurementsSeries):
    """
    PSF beads measurement results related to teh channel
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/PSFBeadsMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/PSFBeadsMeasurement"
    class_name: ClassVar[str] = "PSFBeadsMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PSFBeadsMeasurement

    measurements: Union[Union[dict, Measurement], list[Union[dict, Measurement]]] = None
    channel_name: str = None
    channel_nr: int = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.channel_name):
            self.MissingRequiredField("channel_name")
        if not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self._is_empty(self.channel_nr):
            self.MissingRequiredField("channel_nr")
        if not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredIntensityStdOutlierCount(Measurement):
    """
    Number of beads considered as being too intense and potentially represent a cluster of beads. These beads have a
    robust z-score over the requested threshold for the standard deviation of the intensity. Measurements on these
    beads are not averaged into the measurements. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/ConsideredIntensityStdOutlierCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/ConsideredIntensityStdOutlierCount"
    class_name: ClassVar[str] = "ConsideredIntensityStdOutlierCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredIntensityStdOutlierCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredBadFitAiryZCount(Measurement):
    """
    Number of beads considered as having a bad airy fit quality in the z axis. The fitting measurements are not
    averaged into the measurements. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/ConsideredBadFitAiryZCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/ConsideredBadFitAiryZCount"
    class_name: ClassVar[str] = "ConsideredBadFitAiryZCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitAiryZCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredBadFitAiryYCount(Measurement):
    """
    Number of beads considered as having a bad airy fit quality in the y axis. The fitting measurements are not
    averaged into the measurements. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/ConsideredBadFitAiryYCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/ConsideredBadFitAiryYCount"
    class_name: ClassVar[str] = "ConsideredBadFitAiryYCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitAiryYCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredBadFitAiryXCount(Measurement):
    """
    Number of beads considered as having a bad airy fit quality in the x axis. The fitting measurements are not
    averaged into the measurements. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/ConsideredBadFitAiryXCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/ConsideredBadFitAiryXCount"
    class_name: ClassVar[str] = "ConsideredBadFitAiryXCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitAiryXCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredBadFitGaussianZCount(Measurement):
    """
    Number of beads considered as having a bad gaussian fit quality in the z axis. The fitting measurements are not
    averaged into the measurements. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/ConsideredBadFitGaussianZCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/ConsideredBadFitGaussianZCount"
    class_name: ClassVar[str] = "ConsideredBadFitGaussianZCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitGaussianZCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredBadFitGaussianYCount(Measurement):
    """
    Number of beads considered as having a bad gaussian fit quality in the y axis. The fitting measurements are not
    averaged into the measurements. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/ConsideredBadFitGaussianYCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/ConsideredBadFitGaussianYCount"
    class_name: ClassVar[str] = "ConsideredBadFitGaussianYCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitGaussianYCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConsideredBadFitGaussianXCount(Measurement):
    """
    Number of beads considered as having a bad gaussian fit quality in the x axis. The fitting measurements are not
    averaged into the measurements. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/ConsideredBadFitGaussianXCount"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/ConsideredBadFitGaussianXCount"
    class_name: ClassVar[str] = "ConsideredBadFitGaussianXCount"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitGaussianXCount

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class IntensityIntegratedMean(Measurement):
    """
    Mean integrated intensity of the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/IntensityIntegratedMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/IntensityIntegratedMean"
    class_name: ClassVar[str] = "IntensityIntegratedMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.IntensityIntegratedMean

    value: float = None

@dataclass(repr=False)
class IntensityIntegratedMedian(Measurement):
    """
    Median integrated intensity of the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/IntensityIntegratedMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/IntensityIntegratedMedian"
    class_name: ClassVar[str] = "IntensityIntegratedMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.IntensityIntegratedMedian

    value: float = None

@dataclass(repr=False)
class IntensityMaxMean(Measurement):
    """
    Mean maximum intensity of the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/IntensityMaxMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/IntensityMaxMean"
    class_name: ClassVar[str] = "IntensityMaxMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.IntensityMaxMean

    value: float = None

@dataclass(repr=False)
class IntensityMaxMedian(Measurement):
    """
    Median maximum intensity of the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/IntensityMaxMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/IntensityMaxMedian"
    class_name: ClassVar[str] = "IntensityMaxMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.IntensityMaxMedian

    value: float = None

@dataclass(repr=False)
class IntensityMinMean(Measurement):
    """
    Mean minimum intensity of the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/IntensityMinMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/IntensityMinMean"
    class_name: ClassVar[str] = "IntensityMinMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.IntensityMinMean

    value: float = None

@dataclass(repr=False)
class IntensityMinMedian(Measurement):
    """
    Median minimum intensity of the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/IntensityMinMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/IntensityMinMedian"
    class_name: ClassVar[str] = "IntensityMinMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.IntensityMinMedian

    value: float = None

@dataclass(repr=False)
class IntensityStdMean(Measurement):
    """
    Mean standard deviation of the intensity of the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/IntensityStdMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/IntensityStdMean"
    class_name: ClassVar[str] = "IntensityStdMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.IntensityStdMean

    value: float = None

@dataclass(repr=False)
class IntensityStdMedian(Measurement):
    """
    Median standard deviation of the intensity of the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/IntensityStdMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/IntensityStdMedian"
    class_name: ClassVar[str] = "IntensityStdMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.IntensityStdMedian

    value: float = None

@dataclass(repr=False)
class FitAiryR2ZMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the airy fit in the z axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitAiryR2ZMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitAiryR2ZMean"
    class_name: ClassVar[str] = "FitAiryR2ZMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitAiryR2ZMean

    value: float = None

@dataclass(repr=False)
class FitAiryR2ZMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the airy fit in the z axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitAiryR2ZMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitAiryR2ZMedian"
    class_name: ClassVar[str] = "FitAiryR2ZMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitAiryR2ZMedian

    value: float = None

@dataclass(repr=False)
class FitAiryR2YMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the airy fit in the y axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitAiryR2YMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitAiryR2YMean"
    class_name: ClassVar[str] = "FitAiryR2YMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitAiryR2YMean

    value: float = None

@dataclass(repr=False)
class FitAiryR2YMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the airy fit in the y axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitAiryR2YMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitAiryR2YMedian"
    class_name: ClassVar[str] = "FitAiryR2YMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitAiryR2YMedian

    value: float = None

@dataclass(repr=False)
class FitAiryR2XMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the airy fit in the x axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitAiryR2XMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitAiryR2XMean"
    class_name: ClassVar[str] = "FitAiryR2XMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitAiryR2XMean

    value: float = None

@dataclass(repr=False)
class FitAiryR2XMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the airy fit in the x axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitAiryR2XMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitAiryR2XMedian"
    class_name: ClassVar[str] = "FitAiryR2XMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitAiryR2XMedian

    value: float = None

@dataclass(repr=False)
class FitGaussianR2ZMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the gaussian fit in the z axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitGaussianR2ZMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitGaussianR2ZMean"
    class_name: ClassVar[str] = "FitGaussianR2ZMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitGaussianR2ZMean

    value: float = None

@dataclass(repr=False)
class FitGaussianR2ZMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the gaussian fit in the z axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitGaussianR2ZMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitGaussianR2ZMedian"
    class_name: ClassVar[str] = "FitGaussianR2ZMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitGaussianR2ZMedian

    value: float = None

@dataclass(repr=False)
class FitGaussianR2YMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the gaussian fit in the y axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitGaussianR2YMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitGaussianR2YMean"
    class_name: ClassVar[str] = "FitGaussianR2YMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitGaussianR2YMean

    value: float = None

@dataclass(repr=False)
class FitGaussianR2YMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the gaussian fit in the y axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitGaussianR2YMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitGaussianR2YMedian"
    class_name: ClassVar[str] = "FitGaussianR2YMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitGaussianR2YMedian

    value: float = None

@dataclass(repr=False)
class FitGaussianR2XMean(Measurement):
    """
    Mean coefficient of determination (R^2) for the gaussian fit in the x axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitGaussianR2XMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitGaussianR2XMean"
    class_name: ClassVar[str] = "FitGaussianR2XMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitGaussianR2XMean

    value: float = None

@dataclass(repr=False)
class FitGaussianR2XMedian(Measurement):
    """
    Median coefficient of determination (R^2) for the gaussian fit in the x axis for the analyzed beads. One value per
    channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FitGaussianR2XMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FitGaussianR2XMedian"
    class_name: ClassVar[str] = "FitGaussianR2XMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FitGaussianR2XMedian

    value: float = None

@dataclass(repr=False)
class FwhmPixelZMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the Z axis in pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmPixelZMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmPixelZMean"
    class_name: ClassVar[str] = "FwhmPixelZMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmPixelZMean

    value: float = None

@dataclass(repr=False)
class FwhmPixelZMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the Z axis in pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmPixelZMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmPixelZMedian"
    class_name: ClassVar[str] = "FwhmPixelZMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmPixelZMedian

    value: float = None

@dataclass(repr=False)
class FwhmPixelYMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the Y axis in pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmPixelYMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmPixelYMean"
    class_name: ClassVar[str] = "FwhmPixelYMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmPixelYMean

    value: float = None

@dataclass(repr=False)
class FwhmPixelYMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the Y axis in pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmPixelYMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmPixelYMedian"
    class_name: ClassVar[str] = "FwhmPixelYMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmPixelYMedian

    value: float = None

@dataclass(repr=False)
class FwhmPixelXMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the X axis in pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmPixelXMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmPixelXMean"
    class_name: ClassVar[str] = "FwhmPixelXMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmPixelXMean

    value: float = None

@dataclass(repr=False)
class FwhmPixelXMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the X axis in pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmPixelXMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmPixelXMedian"
    class_name: ClassVar[str] = "FwhmPixelXMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmPixelXMedian

    value: float = None

@dataclass(repr=False)
class FwhmMicronZMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the Z axis in microns. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmMicronZMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmMicronZMean"
    class_name: ClassVar[str] = "FwhmMicronZMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmMicronZMean

    value: float = None

@dataclass(repr=False)
class FwhmMicronZMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the Z axis in microns. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmMicronZMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmMicronZMedian"
    class_name: ClassVar[str] = "FwhmMicronZMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmMicronZMedian

    value: float = None

@dataclass(repr=False)
class FwhmMicronYMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the Y axis in microns. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmMicronYMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmMicronYMean"
    class_name: ClassVar[str] = "FwhmMicronYMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmMicronYMean

    value: float = None

@dataclass(repr=False)
class FwhmMicronYMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the Y axis in microns. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmMicronYMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmMicronYMedian"
    class_name: ClassVar[str] = "FwhmMicronYMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmMicronYMedian

    value: float = None

@dataclass(repr=False)
class FwhmMicronXMean(Measurement):
    """
    Mean FWHM for the analyzed beads in the X axis in microns. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmMicronXMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmMicronXMean"
    class_name: ClassVar[str] = "FwhmMicronXMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmMicronXMean

    value: float = None

@dataclass(repr=False)
class FwhmMicronXMedian(Measurement):
    """
    Median FWHM for the analyzed beads in the X axis in microns. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmMicronXMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmMicronXMedian"
    class_name: ClassVar[str] = "FwhmMicronXMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmMicronXMedian

    value: float = None

@dataclass(repr=False)
class FwhmLateralAsymmetryRatioMean(Measurement):
    """
    Mean lateral FWHM asymmetry ratio for the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmLateralAsymmetryRatioMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmLateralAsymmetryRatioMean"
    class_name: ClassVar[str] = "FwhmLateralAsymmetryRatioMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmLateralAsymmetryRatioMean

    value: float = None

@dataclass(repr=False)
class FwhmLateralAsymmetryRatioMedian(Measurement):
    """
    Median lateral FWHM asymmetry ratio for the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmLateralAsymmetryRatioMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmLateralAsymmetryRatioMedian"
    class_name: ClassVar[str] = "FwhmLateralAsymmetryRatioMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmLateralAsymmetryRatioMedian

    value: float = None

@dataclass(repr=False)
class FwhmAxialAsymmetryRatioMean(Measurement):
    """
    Mean axial FWHM asymmetry ratio for the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmAxialAsymmetryRatioMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmAxialAsymmetryRatioMean"
    class_name: ClassVar[str] = "FwhmAxialAsymmetryRatioMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmAxialAsymmetryRatioMean

    value: float = None

@dataclass(repr=False)
class FwhmAxialAsymmetryRatioMedian(Measurement):
    """
    Median axial FWHM asymmetry ratio for the analyzed beads. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/FwhmAxialAsymmetryRatioMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/FwhmAxialAsymmetryRatioMedian"
    class_name: ClassVar[str] = "FwhmAxialAsymmetryRatioMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FwhmAxialAsymmetryRatioMedian

    value: float = None

@dataclass(repr=False)
class AverageBeadFitAiryR2Z(Measurement):
    """
    Coefficient of determination (R^2) for the airy fit in the Z axis of the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFitAiryR2Z"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFitAiryR2Z"
    class_name: ClassVar[str] = "AverageBeadFitAiryR2Z"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFitAiryR2Z

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFitAiryR2Y(Measurement):
    """
    Coefficient of determination (R^2) for the airy fit in the Y axis of the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFitAiryR2Y"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFitAiryR2Y"
    class_name: ClassVar[str] = "AverageBeadFitAiryR2Y"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFitAiryR2Y

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFitAiryR2X(Measurement):
    """
    Coefficient of determination (R^2) for the airy fit in the X axis of the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFitAiryR2X"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFitAiryR2X"
    class_name: ClassVar[str] = "AverageBeadFitAiryR2X"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFitAiryR2X

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFitGaussianR2Z(Measurement):
    """
    Coefficient of determination (R^2) for the gaussian fit in the Z axis of the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFitGaussianR2Z"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFitGaussianR2Z"
    class_name: ClassVar[str] = "AverageBeadFitGaussianR2Z"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFitGaussianR2Z

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFitGaussianR2Y(Measurement):
    """
    Coefficient of determination (R^2) for the gaussian fit in the Y axis of the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFitGaussianR2Y"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFitGaussianR2Y"
    class_name: ClassVar[str] = "AverageBeadFitGaussianR2Y"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFitGaussianR2Y

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFitGaussianR2X(Measurement):
    """
    Coefficient of determination (R^2) for the gaussian fit in the X axis of the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFitGaussianR2X"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFitGaussianR2X"
    class_name: ClassVar[str] = "AverageBeadFitGaussianR2X"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFitGaussianR2X

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFwhmPixelZ(Measurement):
    """
    FWHM for the average bead in the Z axis in pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFwhmPixelZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFwhmPixelZ"
    class_name: ClassVar[str] = "AverageBeadFwhmPixelZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmPixelZ

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFwhmPixelY(Measurement):
    """
    FWHM for the average bead in the Y axis in pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFwhmPixelY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFwhmPixelY"
    class_name: ClassVar[str] = "AverageBeadFwhmPixelY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmPixelY

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFwhmPixelX(Measurement):
    """
    FWHM for the average bead in the X axis in pixels. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFwhmPixelX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFwhmPixelX"
    class_name: ClassVar[str] = "AverageBeadFwhmPixelX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmPixelX

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFwhmMicronZ(Measurement):
    """
    Average FWHM for the beads in the Z axis in microns. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFwhmMicronZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFwhmMicronZ"
    class_name: ClassVar[str] = "AverageBeadFwhmMicronZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmMicronZ

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFwhmMicronY(Measurement):
    """
    FWHM for the average bead in the Y axis in microns. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFwhmMicronY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFwhmMicronY"
    class_name: ClassVar[str] = "AverageBeadFwhmMicronY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmMicronY

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFwhmMicronX(Measurement):
    """
    FWHM for the average bead in the X axis in microns. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFwhmMicronX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFwhmMicronX"
    class_name: ClassVar[str] = "AverageBeadFwhmMicronX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmMicronX

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFwhmLateralAsymmetryRatio(Measurement):
    """
    Lateral FWHM asymmetry ratio for the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFwhmLateralAsymmetryRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFwhmLateralAsymmetryRatio"
    class_name: ClassVar[str] = "AverageBeadFwhmLateralAsymmetryRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmLateralAsymmetryRatio

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadFwhmAxialAsymmetryRatio(Measurement):
    """
    Axial FWHM asymmetry ratio for the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadFwhmAxialAsymmetryRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadFwhmAxialAsymmetryRatio"
    class_name: ClassVar[str] = "AverageBeadFwhmAxialAsymmetryRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmAxialAsymmetryRatio

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadIntensityIntegrated(Measurement):
    """
    Integrated intensity for the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadIntensityIntegrated"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadIntensityIntegrated"
    class_name: ClassVar[str] = "AverageBeadIntensityIntegrated"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadIntensityIntegrated

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadIntensityMax(Measurement):
    """
    Maximum intensity for the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadIntensityMax"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadIntensityMax"
    class_name: ClassVar[str] = "AverageBeadIntensityMax"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadIntensityMax

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AverageBeadIntensityMin(Measurement):
    """
    Minimum intensity for the average bead. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/AverageBeadIntensityMin"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/AverageBeadIntensityMin"
    class_name: ClassVar[str] = "AverageBeadIntensityMin"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.AverageBeadIntensityMin

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CoRegistrationInputData(MetricsInputData):
    """
    Input data for coregistration measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/CoRegistrationInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/CoRegistrationInputData"
    class_name: ClassVar[str] = "CoRegistrationInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CoRegistrationInputData

    multiwavelength_beads_images: Union[dict[Union[str, ImageName], Union[dict, "Image"]], list[Union[dict, "Image"]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.multiwavelength_beads_images):
            self.MissingRequiredField("multiwavelength_beads_images")
        self._normalize_inlined_as_list(slot_name="multiwavelength_beads_images", slot_type=Image, key_name="name", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CoRegistrationInputParameters(MetricsInputParameters):
    """
    Input parameters for coregistration measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/CoRegistrationInputParameters"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/CoRegistrationInputParameters"
    class_name: ClassVar[str] = "CoRegistrationInputParameters"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CoRegistrationInputParameters

    snr_threshold: float = 10.0
    min_lateral_distance_px: float = 20
    min_axial_distance_px: float = 20
    sigma_min: float = 1.0
    sigma_max: float = 5.0
    fitting_gaussian_r2_threshold: float = 0.95
    reference_channel_nr: int = 0
    robust_z_score_threshold: float = 2.0
    bit_depth: Optional[int] = None
    saturation_threshold: Optional[float] = 0.01

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.snr_threshold):
            self.MissingRequiredField("snr_threshold")
        if not isinstance(self.snr_threshold, float):
            self.snr_threshold = float(self.snr_threshold)

        if self._is_empty(self.min_lateral_distance_px):
            self.MissingRequiredField("min_lateral_distance_px")
        if not isinstance(self.min_lateral_distance_px, float):
            self.min_lateral_distance_px = float(self.min_lateral_distance_px)

        if self._is_empty(self.min_axial_distance_px):
            self.MissingRequiredField("min_axial_distance_px")
        if not isinstance(self.min_axial_distance_px, float):
            self.min_axial_distance_px = float(self.min_axial_distance_px)

        if self._is_empty(self.sigma_min):
            self.MissingRequiredField("sigma_min")
        if not isinstance(self.sigma_min, float):
            self.sigma_min = float(self.sigma_min)

        if self._is_empty(self.sigma_max):
            self.MissingRequiredField("sigma_max")
        if not isinstance(self.sigma_max, float):
            self.sigma_max = float(self.sigma_max)

        if self._is_empty(self.fitting_gaussian_r2_threshold):
            self.MissingRequiredField("fitting_gaussian_r2_threshold")
        if not isinstance(self.fitting_gaussian_r2_threshold, float):
            self.fitting_gaussian_r2_threshold = float(self.fitting_gaussian_r2_threshold)

        if self._is_empty(self.reference_channel_nr):
            self.MissingRequiredField("reference_channel_nr")
        if not isinstance(self.reference_channel_nr, int):
            self.reference_channel_nr = int(self.reference_channel_nr)

        if self._is_empty(self.robust_z_score_threshold):
            self.MissingRequiredField("robust_z_score_threshold")
        if not isinstance(self.robust_z_score_threshold, float):
            self.robust_z_score_threshold = float(self.robust_z_score_threshold)

        if self.bit_depth is not None and not isinstance(self.bit_depth, int):
            self.bit_depth = int(self.bit_depth)

        if self.saturation_threshold is not None and not isinstance(self.saturation_threshold, float):
            self.saturation_threshold = float(self.saturation_threshold)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CoRegistrationOutput(MetricsOutput):
    """
    Output data for coregistration measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/CoRegistrationOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/CoRegistrationOutput"
    class_name: ClassVar[str] = "CoRegistrationOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CoRegistrationOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    validated: Union[bool, Bool] = False
    analyzed_bead_centers: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_lateral_edge: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_self_proximity: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_axial_edge: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    considered_bead_centers_outlier: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    bead_properties: Optional[Union[str, TableName]] = None
    image_properties: Optional[Union[str, TableName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="analyzed_bead_centers", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_lateral_edge", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_self_proximity", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_axial_edge", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="considered_bead_centers_outlier", slot_type=Roi, key_name="name", keyed=True)

        if self.bead_properties is not None and not isinstance(self.bead_properties, TableName):
            self.bead_properties = TableName(self.bead_properties)

        if self.image_properties is not None and not isinstance(self.image_properties, TableName):
            self.image_properties = TableName(self.image_properties)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CoRegistrationMeasurement(MeasurementsSeries):
    """
    Measurement series for coregistration measurements related to the channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/CoRegistrationMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/CoRegistrationMeasurement"
    class_name: ClassVar[str] = "CoRegistrationMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CoRegistrationMeasurement

    measurements: Union[Union[dict, Measurement], list[Union[dict, Measurement]]] = None
    channel_name: str = None
    channel_nr: int = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.channel_name):
            self.MissingRequiredField("channel_name")
        if not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self._is_empty(self.channel_nr):
            self.MissingRequiredField("channel_nr")
        if not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TranslationAbsMeanPixelX(Measurement):
    """
    The mean absolute translation in the x direction in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMeanPixelX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMeanPixelX"
    class_name: ClassVar[str] = "TranslationAbsMeanPixelX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMeanPixelX

    value: float = None

@dataclass(repr=False)
class TranslationAbsMedianPixelX(Measurement):
    """
    The median absolute translation in the x direction in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMedianPixelX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMedianPixelX"
    class_name: ClassVar[str] = "TranslationAbsMedianPixelX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMedianPixelX

    value: float = None

@dataclass(repr=False)
class TranslationAbsMeanPixelY(Measurement):
    """
    The mean absolute translation in the y direction in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMeanPixelY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMeanPixelY"
    class_name: ClassVar[str] = "TranslationAbsMeanPixelY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMeanPixelY

    value: float = None

@dataclass(repr=False)
class TranslationAbsMedianPixelY(Measurement):
    """
    The median absolute translation in the y direction in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMedianPixelY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMedianPixelY"
    class_name: ClassVar[str] = "TranslationAbsMedianPixelY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMedianPixelY

    value: float = None

@dataclass(repr=False)
class TranslationAbsMeanPixelZ(Measurement):
    """
    The mean absolute translation in the z direction in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMeanPixelZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMeanPixelZ"
    class_name: ClassVar[str] = "TranslationAbsMeanPixelZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMeanPixelZ

    value: float = None

@dataclass(repr=False)
class TranslationAbsMedianPixelZ(Measurement):
    """
    The median absolute translation in the z direction in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMedianPixelZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMedianPixelZ"
    class_name: ClassVar[str] = "TranslationAbsMedianPixelZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMedianPixelZ

    value: float = None

@dataclass(repr=False)
class TranslationAbsMeanMicronX(Measurement):
    """
    The mean absolute translation in the x direction in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMeanMicronX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMeanMicronX"
    class_name: ClassVar[str] = "TranslationAbsMeanMicronX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMeanMicronX

    value: float = None

@dataclass(repr=False)
class TranslationAbsMedianMicronX(Measurement):
    """
    The median absolute translation in the x direction in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMedianMicronX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMedianMicronX"
    class_name: ClassVar[str] = "TranslationAbsMedianMicronX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMedianMicronX

    value: float = None

@dataclass(repr=False)
class TranslationAbsMeanMicronY(Measurement):
    """
    The mean absolute translation in the y direction in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMeanMicronY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMeanMicronY"
    class_name: ClassVar[str] = "TranslationAbsMeanMicronY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMeanMicronY

    value: float = None

@dataclass(repr=False)
class TranslationAbsMedianMicronY(Measurement):
    """
    The median absolute translation in the y direction in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMedianMicronY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMedianMicronY"
    class_name: ClassVar[str] = "TranslationAbsMedianMicronY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMedianMicronY

    value: float = None

@dataclass(repr=False)
class TranslationAbsMeanMicronZ(Measurement):
    """
    The mean absolute translation in the z direction in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMeanMicronZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMeanMicronZ"
    class_name: ClassVar[str] = "TranslationAbsMeanMicronZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMeanMicronZ

    value: float = None

@dataclass(repr=False)
class TranslationAbsMedianMicronZ(Measurement):
    """
    The median absolute translation in the z direction in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/TranslationAbsMedianMicronZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/TranslationAbsMedianMicronZ"
    class_name: ClassVar[str] = "TranslationAbsMedianMicronZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TranslationAbsMedianMicronZ

    value: float = None

@dataclass(repr=False)
class DistanceMeanMicron3D(Measurement):
    """
    The mean distance in the 3D space in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/DistanceMeanMicron3D"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/DistanceMeanMicron3D"
    class_name: ClassVar[str] = "DistanceMeanMicron3D"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DistanceMeanMicron3D

    value: float = None

@dataclass(repr=False)
class DistanceMedianMicron3D(Measurement):
    """
    The median distance in the 3D space in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/DistanceMedianMicron3D"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/DistanceMedianMicron3D"
    class_name: ClassVar[str] = "DistanceMedianMicron3D"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DistanceMedianMicron3D

    value: float = None

@dataclass(repr=False)
class RotationMeanZ(Measurement):
    """
    The mean rotation in the z direction in degrees.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/RotationMeanZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/RotationMeanZ"
    class_name: ClassVar[str] = "RotationMeanZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RotationMeanZ

    value: float = None

@dataclass(repr=False)
class LightSourcePowerInputData(MetricsInputData):
    """
    Input data for light source power measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSourcePowerInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSourcePowerInputData"
    class_name: ClassVar[str] = "LightSourcePowerInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSourcePowerInputData

    power_measurements: Union[Union[dict, "PowerMeasurement"], list[Union[dict, "PowerMeasurement"]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.power_measurements):
            self.MissingRequiredField("power_measurements")
        self._normalize_inlined_as_list(slot_name="power_measurements", slot_type=PowerMeasurement, key_name="measurement_datetime", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LightSourcePowerInputParameters(MetricsInputParameters):
    """
    Input parameters for light source power measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSourcePowerInputParameters"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSourcePowerInputParameters"
    class_name: ClassVar[str] = "LightSourcePowerInputParameters"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSourcePowerInputParameters

    linearity_required_measurements: Optional[int] = 10
    short_term_stability_measurement_interval_seconds: Optional[float] = 1.0
    short_term_stability_required_measurements: Optional[int] = 300
    short_term_stability_required_integration_time_seconds: Optional[float] = 0.1
    long_term_stability_measurement_interval_seconds: Optional[float] = 30.0
    long_term_stability_required_measurements: Optional[int] = 240
    long_term_stability_required_integration_time_seconds: Optional[float] = 1.0

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.linearity_required_measurements is not None and not isinstance(self.linearity_required_measurements, int):
            self.linearity_required_measurements = int(self.linearity_required_measurements)

        if self.short_term_stability_measurement_interval_seconds is not None and not isinstance(self.short_term_stability_measurement_interval_seconds, float):
            self.short_term_stability_measurement_interval_seconds = float(self.short_term_stability_measurement_interval_seconds)

        if self.short_term_stability_required_measurements is not None and not isinstance(self.short_term_stability_required_measurements, int):
            self.short_term_stability_required_measurements = int(self.short_term_stability_required_measurements)

        if self.short_term_stability_required_integration_time_seconds is not None and not isinstance(self.short_term_stability_required_integration_time_seconds, float):
            self.short_term_stability_required_integration_time_seconds = float(self.short_term_stability_required_integration_time_seconds)

        if self.long_term_stability_measurement_interval_seconds is not None and not isinstance(self.long_term_stability_measurement_interval_seconds, float):
            self.long_term_stability_measurement_interval_seconds = float(self.long_term_stability_measurement_interval_seconds)

        if self.long_term_stability_required_measurements is not None and not isinstance(self.long_term_stability_required_measurements, int):
            self.long_term_stability_required_measurements = int(self.long_term_stability_required_measurements)

        if self.long_term_stability_required_integration_time_seconds is not None and not isinstance(self.long_term_stability_required_integration_time_seconds, float):
            self.long_term_stability_required_integration_time_seconds = float(self.long_term_stability_required_integration_time_seconds)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LightSourcePowerOutput(MetricsOutput):
    """
    Output data for light source power measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSourcePowerOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSourcePowerOutput"
    class_name: ClassVar[str] = "LightSourcePowerOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSourcePowerOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    validated: Union[bool, Bool] = False

@dataclass(repr=False)
class LightSourcePowerMeasurement(MeasurementsSeries):
    """
    Key measurements for light source power measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSourcePowerMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSourcePowerMeasurement"
    class_name: ClassVar[str] = "LightSourcePowerMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSourcePowerMeasurement

    measurements: Union[Union[dict, Measurement], list[Union[dict, Measurement]]] = None
    measuring_instrument: Union[str, InstrumentName] = None
    measured_device: Union[str, DeviceName] = None
    measuring_location: Optional[Union[str, "MeasuringLocationEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.measuring_instrument):
            self.MissingRequiredField("measuring_instrument")
        if not isinstance(self.measuring_instrument, InstrumentName):
            self.measuring_instrument = InstrumentName(self.measuring_instrument)

        if self._is_empty(self.measured_device):
            self.MissingRequiredField("measured_device")
        if not isinstance(self.measured_device, DeviceName):
            self.measured_device = DeviceName(self.measured_device)

        if self.measuring_location is not None and not isinstance(self.measuring_location, MeasuringLocationEnum):
            self.measuring_location = MeasuringLocationEnum(self.measuring_location)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PowerMeasurement(YAMLRoot):
    """
    A single power measurement for a light source.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerMeasurement"
    class_name: ClassVar[str] = "PowerMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerMeasurement

    measurement_datetime: Union[str, XSDDateTime] = None
    measuring_location: Optional[Union[str, "MeasuringLocationEnum"]] = None
    light_source: Optional[Union[str, LightSourceName]] = None
    power_meter: Optional[str] = None
    power_set_point: Optional[float] = None
    power_mw: Optional[float] = None
    integration_time_seconds: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.measurement_datetime):
            self.MissingRequiredField("measurement_datetime")
        if not isinstance(self.measurement_datetime, XSDDateTime):
            self.measurement_datetime = XSDDateTime(self.measurement_datetime)

        if self.measuring_location is not None and not isinstance(self.measuring_location, MeasuringLocationEnum):
            self.measuring_location = MeasuringLocationEnum(self.measuring_location)

        if self.light_source is not None and not isinstance(self.light_source, LightSourceName):
            self.light_source = LightSourceName(self.light_source)

        if self.power_meter is not None and not isinstance(self.power_meter, str):
            self.power_meter = str(self.power_meter)

        if self.power_set_point is not None and not isinstance(self.power_set_point, float):
            self.power_set_point = float(self.power_set_point)

        if self.power_mw is not None and not isinstance(self.power_mw, float):
            self.power_mw = float(self.power_mw)

        if self.integration_time_seconds is not None and not isinstance(self.integration_time_seconds, float):
            self.integration_time_seconds = float(self.integration_time_seconds)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NrOfMeasurements(Measurement):
    """
    The number of power measurements taken.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/NrOfMeasurements"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/NrOfMeasurements"
    class_name: ClassVar[str] = "NrOfMeasurements"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.NrOfMeasurements

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PowerMeanMw(Measurement):
    """
    The mean power measured in milliwatts.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerMeanMw"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerMeanMw"
    class_name: ClassVar[str] = "PowerMeanMw"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerMeanMw

    value: float = None

@dataclass(repr=False)
class PowerMedianMw(Measurement):
    """
    The median power measured in milliwatts.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerMedianMw"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerMedianMw"
    class_name: ClassVar[str] = "PowerMedianMw"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerMedianMw

    value: float = None

@dataclass(repr=False)
class PowerStdMw(Measurement):
    """
    The standard deviation of the power measured in milliwatts.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerStdMw"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerStdMw"
    class_name: ClassVar[str] = "PowerStdMw"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerStdMw

    value: float = None

@dataclass(repr=False)
class PowerMinMw(Measurement):
    """
    The minimum power measured in milliwatts.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerMinMw"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerMinMw"
    class_name: ClassVar[str] = "PowerMinMw"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerMinMw

    value: float = None

@dataclass(repr=False)
class PowerMaxMw(Measurement):
    """
    The maximum power measured in milliwatts.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerMaxMw"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerMaxMw"
    class_name: ClassVar[str] = "PowerMaxMw"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerMaxMw

    value: float = None

@dataclass(repr=False)
class PowerLinearityStartDatetime(Measurement):
    """
    The datetime of the first measurement used to calculate power linearity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerLinearityStartDatetime"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerLinearityStartDatetime"
    class_name: ClassVar[str] = "PowerLinearityStartDatetime"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerLinearityStartDatetime

    value: Union[str, XSDDateTime] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, XSDDateTime):
            self.value = XSDDateTime(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PowerLinearityEndDatetime(Measurement):
    """
    The datetime of the last measurement used to calculate power linearity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerLinearityEndDatetime"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerLinearityEndDatetime"
    class_name: ClassVar[str] = "PowerLinearityEndDatetime"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerLinearityEndDatetime

    value: Union[str, XSDDateTime] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, XSDDateTime):
            self.value = XSDDateTime(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PowerLinearitySlope(Measurement):
    """
    The slope of the linear regression model that fits output power as a function of the set point.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerLinearitySlope"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerLinearitySlope"
    class_name: ClassVar[str] = "PowerLinearitySlope"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerLinearitySlope

    value: float = None

@dataclass(repr=False)
class PowerLinearityIntercept(Measurement):
    """
    The intercept of the linear regression model that fits output power as a function of the set point.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerLinearityIntercept"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerLinearityIntercept"
    class_name: ClassVar[str] = "PowerLinearityIntercept"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerLinearityIntercept

    value: float = None

@dataclass(repr=False)
class PowerLinearityCoefficientOfDetermination(Measurement):
    """
    The coefficient of determination a linear regression model fits output power as a function of the set point.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerLinearityCoefficientOfDetermination"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerLinearityCoefficientOfDetermination"
    class_name: ClassVar[str] = "PowerLinearityCoefficientOfDetermination"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerLinearityCoefficientOfDetermination

    value: float = None

@dataclass(repr=False)
class PowerLinearityPValue(Measurement):
    """
    The p-value of the linear regression model that fits output power as a function of the set point.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerLinearityPValue"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerLinearityPValue"
    class_name: ClassVar[str] = "PowerLinearityPValue"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerLinearityPValue

    value: float = None

@dataclass(repr=False)
class PowerLinearityStdErr(Measurement):
    """
    The standard error of the linear regression model that fits output power as a function of the set point.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerLinearityStdErr"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerLinearityStdErr"
    class_name: ClassVar[str] = "PowerLinearityStdErr"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerLinearityStdErr

    value: float = None

@dataclass(repr=False)
class ShortTermPowerStabilityStartDatetime(Measurement):
    """
    The datetime of the first measurement used to calculate short term power stability.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/ShortTermPowerStabilityStartDatetime"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/ShortTermPowerStabilityStartDatetime"
    class_name: ClassVar[str] = "ShortTermPowerStabilityStartDatetime"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ShortTermPowerStabilityStartDatetime

    value: Union[str, XSDDateTime] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, XSDDateTime):
            self.value = XSDDateTime(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ShortTermPowerStabilityEndDatetime(Measurement):
    """
    The datetime of the last measurement used to calculate short term power stability.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/ShortTermPowerStabilityEndDatetime"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/ShortTermPowerStabilityEndDatetime"
    class_name: ClassVar[str] = "ShortTermPowerStabilityEndDatetime"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ShortTermPowerStabilityEndDatetime

    value: Union[str, XSDDateTime] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, XSDDateTime):
            self.value = XSDDateTime(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ShortTermPowerStability(Measurement):
    """
    The short term stability of the light source
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/ShortTermPowerStability"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/ShortTermPowerStability"
    class_name: ClassVar[str] = "ShortTermPowerStability"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ShortTermPowerStability

    value: float = None

@dataclass(repr=False)
class LongTermPowerStabilityStartDatetime(Measurement):
    """
    The datetime of the first measurement used to calculate long term power stability.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LongTermPowerStabilityStartDatetime"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LongTermPowerStabilityStartDatetime"
    class_name: ClassVar[str] = "LongTermPowerStabilityStartDatetime"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LongTermPowerStabilityStartDatetime

    value: Union[str, XSDDateTime] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, XSDDateTime):
            self.value = XSDDateTime(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LongTermPowerStabilityEndDatetime(Measurement):
    """
    The datetime of the last measurement used to calculate long term power stability.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LongTermPowerStabilityEndDatetime"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LongTermPowerStabilityEndDatetime"
    class_name: ClassVar[str] = "LongTermPowerStabilityEndDatetime"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LongTermPowerStabilityEndDatetime

    value: Union[str, XSDDateTime] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, XSDDateTime):
            self.value = XSDDateTime(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LongTermPowerStability(Measurement):
    """
    The long term stability of the light source
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LongTermPowerStability"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LongTermPowerStability"
    class_name: ClassVar[str] = "LongTermPowerStability"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LongTermPowerStability

    value: float = None

@dataclass(repr=False)
class StageDriftInputData(MetricsInputData):
    """
    Input data for the StageDrift analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StageDriftInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StageDriftInputData"
    class_name: ClassVar[str] = "StageDriftInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StageDriftInputData

    beads_images: Union[Union[str, ImageName], list[Union[str, ImageName]]] = None
    analysis_rois: Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.beads_images):
            self.MissingRequiredField("beads_images")
        if not isinstance(self.beads_images, list):
            self.beads_images = [self.beads_images] if self.beads_images is not None else []
        self.beads_images = [v if isinstance(v, ImageName) else ImageName(v) for v in self.beads_images]

        if not isinstance(self.analysis_rois, list):
            self.analysis_rois = [self.analysis_rois] if self.analysis_rois is not None else []
        self.analysis_rois = [v if isinstance(v, RoiName) else RoiName(v) for v in self.analysis_rois]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StageDriftInputParameters(MetricsInputParameters):
    """
    Input parameters for the StageDrift analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StageDriftInputParameters"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StageDriftInputParameters"
    class_name: ClassVar[str] = "StageDriftInputParameters"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StageDriftInputParameters

    snr_threshold: float = 10.0
    reference_frame_nr: int = 0
    channel_nr: Optional[int] = 0
    bit_depth: Optional[int] = None
    saturation_threshold: Optional[float] = 0.01

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.snr_threshold):
            self.MissingRequiredField("snr_threshold")
        if not isinstance(self.snr_threshold, float):
            self.snr_threshold = float(self.snr_threshold)

        if self._is_empty(self.reference_frame_nr):
            self.MissingRequiredField("reference_frame_nr")
        if not isinstance(self.reference_frame_nr, int):
            self.reference_frame_nr = int(self.reference_frame_nr)

        if self.channel_nr is not None and not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.bit_depth is not None and not isinstance(self.bit_depth, int):
            self.bit_depth = int(self.bit_depth)

        if self.saturation_threshold is not None and not isinstance(self.saturation_threshold, float):
            self.saturation_threshold = float(self.saturation_threshold)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StageDriftOutput(MetricsOutput):
    """
    Output of the Stage Drift analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StageDriftOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StageDriftOutput"
    class_name: ClassVar[str] = "StageDriftOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StageDriftOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    validated: Union[bool, Bool] = False
    image_properties: Optional[Union[str, TableName]] = None
    mean_square_displacements: Optional[Union[str, TableName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.image_properties is not None and not isinstance(self.image_properties, TableName):
            self.image_properties = TableName(self.image_properties)

        if self.mean_square_displacements is not None and not isinstance(self.mean_square_displacements, TableName):
            self.mean_square_displacements = TableName(self.mean_square_displacements)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StageDriftMeasurement(MeasurementsSeries):
    """
    Measurement results for the Stage Drift analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StageDriftMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StageDriftMeasurement"
    class_name: ClassVar[str] = "StageDriftMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StageDriftMeasurement

    measurements: Union[Union[dict, Measurement], list[Union[dict, Measurement]]] = None

@dataclass(repr=False)
class StabilizationTimePointX(Measurement):
    """
    The timepoint at which the stage achieves relative stabilization in x.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StabilizationTimePointX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StabilizationTimePointX"
    class_name: ClassVar[str] = "StabilizationTimePointX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StabilizationTimePointX

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StabilizationTimePointY(Measurement):
    """
    The timepoint at which the stage achieves relative stabilization in y.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StabilizationTimePointY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StabilizationTimePointY"
    class_name: ClassVar[str] = "StabilizationTimePointY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StabilizationTimePointY

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StabilizationTimePointZ(Measurement):
    """
    The timepoint at which the stage achieves relative stabilization in z.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StabilizationTimePointZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StabilizationTimePointZ"
    class_name: ClassVar[str] = "StabilizationTimePointZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StabilizationTimePointZ

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StabilizationTimePoint3D(Measurement):
    """
    The timepoint at which the stage achieves relative stabilization in 3d.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StabilizationTimePoint3D"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StabilizationTimePoint3D"
    class_name: ClassVar[str] = "StabilizationTimePoint3D"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StabilizationTimePoint3D

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RelativePositionPixelXMean(Measurement):
    """
    The mean relative position of the stage in x in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionPixelXMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionPixelXMean"
    class_name: ClassVar[str] = "RelativePositionPixelXMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionPixelXMean

    value: float = None

@dataclass(repr=False)
class RelativePositionPixelXMedian(Measurement):
    """
    The median relative position of the stage in x in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionPixelXMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionPixelXMedian"
    class_name: ClassVar[str] = "RelativePositionPixelXMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionPixelXMedian

    value: float = None

@dataclass(repr=False)
class RelativePositionPixelYMean(Measurement):
    """
    The mean relative position of the stage in y in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionPixelYMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionPixelYMean"
    class_name: ClassVar[str] = "RelativePositionPixelYMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionPixelYMean

    value: float = None

@dataclass(repr=False)
class RelativePositionPixelYMedian(Measurement):
    """
    The median relative position of the stage in y in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionPixelYMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionPixelYMedian"
    class_name: ClassVar[str] = "RelativePositionPixelYMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionPixelYMedian

    value: float = None

@dataclass(repr=False)
class RelativePositionPixelZMean(Measurement):
    """
    The mean relative position of the stage in z in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionPixelZMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionPixelZMean"
    class_name: ClassVar[str] = "RelativePositionPixelZMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionPixelZMean

    value: float = None

@dataclass(repr=False)
class RelativePositionPixelZMedian(Measurement):
    """
    The median relative position of the stage in z in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionPixelZMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionPixelZMedian"
    class_name: ClassVar[str] = "RelativePositionPixelZMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionPixelZMedian

    value: float = None

@dataclass(repr=False)
class RelativePositionMicronXMean(Measurement):
    """
    The mean relative position of the stage in x in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionMicronXMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionMicronXMean"
    class_name: ClassVar[str] = "RelativePositionMicronXMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionMicronXMean

    value: float = None

@dataclass(repr=False)
class RelativePositionMicronXMedian(Measurement):
    """
    The median relative position of the stage in x in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionMicronXMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionMicronXMedian"
    class_name: ClassVar[str] = "RelativePositionMicronXMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionMicronXMedian

    value: float = None

@dataclass(repr=False)
class RelativePositionMicronYMean(Measurement):
    """
    The mean relative position of the stage in y in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionMicronYMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionMicronYMean"
    class_name: ClassVar[str] = "RelativePositionMicronYMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionMicronYMean

    value: float = None

@dataclass(repr=False)
class RelativePositionMicronYMedian(Measurement):
    """
    The median relative position of the stage in y in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionMicronYMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionMicronYMedian"
    class_name: ClassVar[str] = "RelativePositionMicronYMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionMicronYMedian

    value: float = None

@dataclass(repr=False)
class RelativePositionMicronZMean(Measurement):
    """
    The mean relative position of the stage in z in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionMicronZMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionMicronZMean"
    class_name: ClassVar[str] = "RelativePositionMicronZMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionMicronZMean

    value: float = None

@dataclass(repr=False)
class RelativePositionMicronZMedian(Measurement):
    """
    The median relative position of the stage in z in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/RelativePositionMicronZMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/RelativePositionMicronZMedian"
    class_name: ClassVar[str] = "RelativePositionMicronZMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.RelativePositionMicronZMedian

    value: float = None

@dataclass(repr=False)
class DisplacementPixelXMean(Measurement):
    """
    The mean absolute displacement of the stage in x in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementPixelXMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementPixelXMean"
    class_name: ClassVar[str] = "DisplacementPixelXMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementPixelXMean

    value: float = None

@dataclass(repr=False)
class DisplacementPixelXMedian(Measurement):
    """
    The median absolute displacement of the stage in x in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementPixelXMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementPixelXMedian"
    class_name: ClassVar[str] = "DisplacementPixelXMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementPixelXMedian

    value: float = None

@dataclass(repr=False)
class DisplacementPixelYMean(Measurement):
    """
    The mean absolute displacement of the stage in y in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementPixelYMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementPixelYMean"
    class_name: ClassVar[str] = "DisplacementPixelYMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementPixelYMean

    value: float = None

@dataclass(repr=False)
class DisplacementPixelYMedian(Measurement):
    """
    The median absolute displacement of the stage in y in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementPixelYMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementPixelYMedian"
    class_name: ClassVar[str] = "DisplacementPixelYMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementPixelYMedian

    value: float = None

@dataclass(repr=False)
class DisplacementPixelZMean(Measurement):
    """
    The mean absolute displacement of the stage in z in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementPixelZMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementPixelZMean"
    class_name: ClassVar[str] = "DisplacementPixelZMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementPixelZMean

    value: float = None

@dataclass(repr=False)
class DisplacementPixelZMedian(Measurement):
    """
    The median absolute displacement of the stage in z in pixels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementPixelZMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementPixelZMedian"
    class_name: ClassVar[str] = "DisplacementPixelZMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementPixelZMedian

    value: float = None

@dataclass(repr=False)
class DisplacementMicronXMean(Measurement):
    """
    The mean absolute displacement of the stage in x in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementMicronXMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementMicronXMean"
    class_name: ClassVar[str] = "DisplacementMicronXMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementMicronXMean

    value: float = None

@dataclass(repr=False)
class DisplacementMicronXMedian(Measurement):
    """
    The median absolute displacement of the stage in x in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementMicronXMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementMicronXMedian"
    class_name: ClassVar[str] = "DisplacementMicronXMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementMicronXMedian

    value: float = None

@dataclass(repr=False)
class DisplacementMicronYMean(Measurement):
    """
    The mean absolute displacement of the stage in y in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementMicronYMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementMicronYMean"
    class_name: ClassVar[str] = "DisplacementMicronYMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementMicronYMean

    value: float = None

@dataclass(repr=False)
class DisplacementMicronYMedian(Measurement):
    """
    The median absolute displacement of the stage in y in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementMicronYMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementMicronYMedian"
    class_name: ClassVar[str] = "DisplacementMicronYMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementMicronYMedian

    value: float = None

@dataclass(repr=False)
class DisplacementMicronZMean(Measurement):
    """
    The mean absolute displacement of the stage in z in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementMicronZMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementMicronZMean"
    class_name: ClassVar[str] = "DisplacementMicronZMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementMicronZMean

    value: float = None

@dataclass(repr=False)
class DisplacementMicronZMedian(Measurement):
    """
    The median absolute displacement of the stage in z in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementMicronZMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementMicronZMedian"
    class_name: ClassVar[str] = "DisplacementMicronZMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementMicronZMedian

    value: float = None

@dataclass(repr=False)
class DisplacementMicron3DMean(Measurement):
    """
    The mean absolute displacement of the stage in 3d in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementMicron3DMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementMicron3DMean"
    class_name: ClassVar[str] = "DisplacementMicron3DMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementMicron3DMean

    value: float = None

@dataclass(repr=False)
class DisplacementMicron3DMedian(Measurement):
    """
    The median absolute displacement of the stage in 3d in microns.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/DisplacementMicron3DMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/DisplacementMicron3DMedian"
    class_name: ClassVar[str] = "DisplacementMicron3DMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DisplacementMicron3DMedian

    value: float = None

@dataclass(repr=False)
class VelocityMicronPerSecXMean(Measurement):
    """
    The mean velocity at which the stage moves in x in microns per second.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/VelocityMicronPerSecXMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/VelocityMicronPerSecXMean"
    class_name: ClassVar[str] = "VelocityMicronPerSecXMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.VelocityMicronPerSecXMean

    value: float = None

@dataclass(repr=False)
class VelocityMicronPerSecXMedian(Measurement):
    """
    The median velocity at which the stage moves in x in microns per second.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/VelocityMicronPerSecXMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/VelocityMicronPerSecXMedian"
    class_name: ClassVar[str] = "VelocityMicronPerSecXMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.VelocityMicronPerSecXMedian

    value: float = None

@dataclass(repr=False)
class VelocityMicronPerSecYMean(Measurement):
    """
    The mean velocity at which the stage moves in y in microns per second.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/VelocityMicronPerSecYMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/VelocityMicronPerSecYMean"
    class_name: ClassVar[str] = "VelocityMicronPerSecYMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.VelocityMicronPerSecYMean

    value: float = None

@dataclass(repr=False)
class VelocityMicronPerSecYMedian(Measurement):
    """
    The median velocity at which the stage moves in y in microns per second.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/VelocityMicronPerSecYMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/VelocityMicronPerSecYMedian"
    class_name: ClassVar[str] = "VelocityMicronPerSecYMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.VelocityMicronPerSecYMedian

    value: float = None

@dataclass(repr=False)
class VelocityMicronPerSecZMean(Measurement):
    """
    The mean velocity at which the stage moves in z in microns per second.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/VelocityMicronPerSecZMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/VelocityMicronPerSecZMean"
    class_name: ClassVar[str] = "VelocityMicronPerSecZMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.VelocityMicronPerSecZMean

    value: float = None

@dataclass(repr=False)
class VelocityMicronPerSecZMedian(Measurement):
    """
    The median velocity at which the stage moves in z in microns per second.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/VelocityMicronPerSecZMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/VelocityMicronPerSecZMedian"
    class_name: ClassVar[str] = "VelocityMicronPerSecZMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.VelocityMicronPerSecZMedian

    value: float = None

@dataclass(repr=False)
class VelocityMicronPerSec3DMean(Measurement):
    """
    The mean velocity at which the stage moves in 3d in microns per second.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/VelocityMicronPerSec3DMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/VelocityMicronPerSec3DMean"
    class_name: ClassVar[str] = "VelocityMicronPerSec3DMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.VelocityMicronPerSec3DMean

    value: float = None

@dataclass(repr=False)
class VelocityMicronPerSec3DMedian(Measurement):
    """
    The median velocity at which the stage moves in 3d in microns per second.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/VelocityMicronPerSec3DMedian"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/VelocityMicronPerSec3DMedian"
    class_name: ClassVar[str] = "VelocityMicronPerSec3DMedian"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.VelocityMicronPerSec3DMedian

    value: float = None

@dataclass(repr=False)
class MsdSlopePixelX(Measurement):
    """
    The slope of the MSD in x in pixels^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdSlopePixelX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdSlopePixelX"
    class_name: ClassVar[str] = "MsdSlopePixelX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdSlopePixelX

    value: float = None

@dataclass(repr=False)
class MsdSlopePixelY(Measurement):
    """
    The slope of the MSD in y in pixels^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdSlopePixelY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdSlopePixelY"
    class_name: ClassVar[str] = "MsdSlopePixelY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdSlopePixelY

    value: float = None

@dataclass(repr=False)
class MsdSlopePixelZ(Measurement):
    """
    The slope of the MSD in z in pixels^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdSlopePixelZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdSlopePixelZ"
    class_name: ClassVar[str] = "MsdSlopePixelZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdSlopePixelZ

    value: float = None

@dataclass(repr=False)
class MsdSlopeMicronX(Measurement):
    """
    The slope of the MSD in x in microns^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdSlopeMicronX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdSlopeMicronX"
    class_name: ClassVar[str] = "MsdSlopeMicronX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdSlopeMicronX

    value: float = None

@dataclass(repr=False)
class MsdSlopeMicronY(Measurement):
    """
    The slope of the MSD in y in microns^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdSlopeMicronY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdSlopeMicronY"
    class_name: ClassVar[str] = "MsdSlopeMicronY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdSlopeMicronY

    value: float = None

@dataclass(repr=False)
class MsdSlopeMicronZ(Measurement):
    """
    The slope of the MSD in z in microns^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdSlopeMicronZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdSlopeMicronZ"
    class_name: ClassVar[str] = "MsdSlopeMicronZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdSlopeMicronZ

    value: float = None

@dataclass(repr=False)
class MsdSlopeMicron3D(Measurement):
    """
    The slope of the MSD in 3d in microns^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdSlopeMicron3D"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdSlopeMicron3D"
    class_name: ClassVar[str] = "MsdSlopeMicron3D"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdSlopeMicron3D

    value: float = None

@dataclass(repr=False)
class MsdInterceptPixelX(Measurement):
    """
    The intercept of the MSD in x in pixels^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdInterceptPixelX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdInterceptPixelX"
    class_name: ClassVar[str] = "MsdInterceptPixelX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdInterceptPixelX

    value: float = None

@dataclass(repr=False)
class MsdInterceptPixelY(Measurement):
    """
    The intercept of the MSD in y in pixels^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdInterceptPixelY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdInterceptPixelY"
    class_name: ClassVar[str] = "MsdInterceptPixelY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdInterceptPixelY

    value: float = None

@dataclass(repr=False)
class MsdInterceptPixelZ(Measurement):
    """
    The intercept of the MSD in z in pixels^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdInterceptPixelZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdInterceptPixelZ"
    class_name: ClassVar[str] = "MsdInterceptPixelZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdInterceptPixelZ

    value: float = None

@dataclass(repr=False)
class MsdInterceptMicronX(Measurement):
    """
    The intercept of the MSD in x in microns^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdInterceptMicronX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdInterceptMicronX"
    class_name: ClassVar[str] = "MsdInterceptMicronX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdInterceptMicronX

    value: float = None

@dataclass(repr=False)
class MsdInterceptMicronY(Measurement):
    """
    The intercept of the MSD in y in microns^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdInterceptMicronY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdInterceptMicronY"
    class_name: ClassVar[str] = "MsdInterceptMicronY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdInterceptMicronY

    value: float = None

@dataclass(repr=False)
class MsdInterceptMicronZ(Measurement):
    """
    The intercept of the MSD in z in microns^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdInterceptMicronZ"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdInterceptMicronZ"
    class_name: ClassVar[str] = "MsdInterceptMicronZ"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdInterceptMicronZ

    value: float = None

@dataclass(repr=False)
class MsdInterceptMicron3D(Measurement):
    """
    The intercept of the MSD in 3d in microns^2.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdInterceptMicron3D"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdInterceptMicron3D"
    class_name: ClassVar[str] = "MsdInterceptMicron3D"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdInterceptMicron3D

    value: float = None

@dataclass(repr=False)
class MsdR2X(Measurement):
    """
    The R^2 of the MSD in x.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdR2X"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdR2X"
    class_name: ClassVar[str] = "MsdR2X"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdR2X

    value: float = None

@dataclass(repr=False)
class MsdR2Y(Measurement):
    """
    The R^2 of the MSD in y.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdR2Y"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdR2Y"
    class_name: ClassVar[str] = "MsdR2Y"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdR2Y

    value: float = None

@dataclass(repr=False)
class MsdR2Z(Measurement):
    """
    The R^2 of the MSD in z.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdR2Z"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdR2Z"
    class_name: ClassVar[str] = "MsdR2Z"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdR2Z

    value: float = None

@dataclass(repr=False)
class MsdR23D(Measurement):
    """
    The R^2 of the MSD in 3d.# slots:
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/MsdR23D"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/MsdR23D"
    class_name: ClassVar[str] = "MsdR23D"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MsdR23D

    value: float = None

@dataclass(repr=False)
class UserExperimentInputData(MetricsInputData):
    """
    Input data for the UserExperiment analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/UserExperimentInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/UserExperimentInputData"
    class_name: ClassVar[str] = "UserExperimentInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.UserExperimentInputData

    user_experiment_images: Union[dict[Union[str, ImageName], Union[dict, "Image"]], list[Union[dict, "Image"]]] = empty_dict()
    orthogonal_rois: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()
    profile_rois: Optional[Union[dict[Union[str, RoiName], Union[dict, "Roi"]], list[Union[dict, "Roi"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.user_experiment_images):
            self.MissingRequiredField("user_experiment_images")
        self._normalize_inlined_as_list(slot_name="user_experiment_images", slot_type=Image, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="orthogonal_rois", slot_type=Roi, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="profile_rois", slot_type=Roi, key_name="name", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserExperimentInputParameters(MetricsInputParameters):
    """
    Input parameters for the UserExperiment analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/UserExperimentInputParameters"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/UserExperimentInputParameters"
    class_name: ClassVar[str] = "UserExperimentInputParameters"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.UserExperimentInputParameters

    bit_depth: Optional[int] = None
    saturation_threshold: Optional[float] = 0.01

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.bit_depth is not None and not isinstance(self.bit_depth, int):
            self.bit_depth = int(self.bit_depth)

        if self.saturation_threshold is not None and not isinstance(self.saturation_threshold, float):
            self.saturation_threshold = float(self.saturation_threshold)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserExperimentOutput(MetricsOutput):
    """
    Output data for the UserExperiment analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/UserExperimentOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/UserExperimentOutput"
    class_name: ClassVar[str] = "UserExperimentOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.UserExperimentOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    validated: Union[bool, Bool] = False
    intensity_profiles: Optional[Union[dict[Union[str, TableName], Union[dict, "Table"]], list[Union[dict, "Table"]]]] = empty_dict()
    orthogonal_images: Optional[Union[dict[Union[str, OrthogonalImageName], Union[dict, "OrthogonalImage"]], list[Union[dict, "OrthogonalImage"]]]] = empty_dict()
    fft_images: Optional[Union[dict[Union[str, ImageName], Union[dict, "Image"]], list[Union[dict, "Image"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="intensity_profiles", slot_type=Table, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="orthogonal_images", slot_type=OrthogonalImage, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="fft_images", slot_type=Image, key_name="name", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserExperimentMeasurement(MeasurementsSeries):
    """
    Measurement results for the UserExperiment analysis related to the channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/UserExperimentMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/UserExperimentMeasurement"
    class_name: ClassVar[str] = "UserExperimentMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.UserExperimentMeasurement

    measurements: Union[Union[dict, Measurement], list[Union[dict, Measurement]]] = None
    channel_name: str = None
    channel_nr: int = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.channel_name):
            self.MissingRequiredField("channel_name")
        if not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self._is_empty(self.channel_nr):
            self.MissingRequiredField("channel_nr")
        if not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VariationCoefficient(Measurement):
    """
    The variation coefficient of the signal of the image. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/VariationCoefficient"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/VariationCoefficient"
    class_name: ClassVar[str] = "VariationCoefficient"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.VariationCoefficient

    value: float = None

@dataclass(repr=False)
class SaturatedChannels(Measurement):
    """
    The channels that are saturated in the image. One value per channel.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/SaturatedChannels"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/SaturatedChannels"
    class_name: ClassVar[str] = "SaturatedChannels"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.SaturatedChannels

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


MetaObject = Any

@dataclass(repr=False)
class NamedObject(YAMLRoot):
    """
    An object with a name and a description
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/NamedObject"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/NamedObject"
    class_name: ClassVar[str] = "NamedObject"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.NamedObject

    name: Union[str, NamedObjectName] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, NamedObjectName):
            self.name = NamedObjectName(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MetricsObject(NamedObject):
    """
    A base object for all microscope-metrics objects.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/MetricsObject"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/MetricsObject"
    class_name: ClassVar[str] = "MetricsObject"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MetricsObject

    name: Union[str, MetricsObjectName] = None
    data_reference: Optional[Union[dict, "DataReference"]] = None
    linked_references: Optional[Union[Union[dict, "DataReference"], list[Union[dict, "DataReference"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.data_reference is not None and not isinstance(self.data_reference, DataReference):
            self.data_reference = DataReference(**as_dict(self.data_reference))

        if not isinstance(self.linked_references, list):
            self.linked_references = [self.linked_references] if self.linked_references is not None else []
        self.linked_references = [v if isinstance(v, DataReference) else DataReference(**as_dict(v)) for v in self.linked_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Comment(MetricsObject):
    """
    A comment
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Comment"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Comment"
    class_name: ClassVar[str] = "Comment"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Comment

    name: Union[str, CommentName] = None
    comment_datetime: Union[str, XSDDateTime] = None
    comment_type: Union[str, "CommentTypesEnum"] = None
    text: str = None
    author: Optional[Union[str, ExperimenterName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, CommentName):
            self.name = CommentName(self.name)

        if self._is_empty(self.comment_datetime):
            self.MissingRequiredField("comment_datetime")
        if not isinstance(self.comment_datetime, XSDDateTime):
            self.comment_datetime = XSDDateTime(self.comment_datetime)

        if self._is_empty(self.comment_type):
            self.MissingRequiredField("comment_type")
        if not isinstance(self.comment_type, CommentTypesEnum):
            self.comment_type = CommentTypesEnum(self.comment_type)

        if self._is_empty(self.text):
            self.MissingRequiredField("text")
        if not isinstance(self.text, str):
            self.text = str(self.text)

        if self.author is not None and not isinstance(self.author, ExperimenterName):
            self.author = ExperimenterName(self.author)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MetricsDatasetCollection(MetricsObject):
    """
    A collection of microscope-metrics datasets
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/MetricsDatasetCollection"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/MetricsDatasetCollection"
    class_name: ClassVar[str] = "MetricsDatasetCollection"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MetricsDatasetCollection

    name: Union[str, MetricsDatasetCollectionName] = None
    dataset_collection: Optional[Union[dict[Union[str, MetricsDatasetName], Union[dict, "MetricsDataset"]], list[Union[dict, "MetricsDataset"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, MetricsDatasetCollectionName):
            self.name = MetricsDatasetCollectionName(self.name)

        self._normalize_inlined_as_list(slot_name="dataset_collection", slot_type=MetricsDataset, key_name="name", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HarmonizedMetricsDatasetCollection(MetricsDatasetCollection):
    """
    A collection of harmonized microscope-metrics datasets. All of the datasets in the collection share the same
    analysis and processing parameters.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/HarmonizedMetricsDatasetCollection"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/HarmonizedMetricsDatasetCollection"
    class_name: ClassVar[str] = "HarmonizedMetricsDatasetCollection"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HarmonizedMetricsDatasetCollection

    name: Union[str, HarmonizedMetricsDatasetCollectionName] = None
    dataset_class: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, HarmonizedMetricsDatasetCollectionName):
            self.name = HarmonizedMetricsDatasetCollectionName(self.name)

        if self._is_empty(self.dataset_class):
            self.MissingRequiredField("dataset_class")
        if not isinstance(self.dataset_class, str):
            self.dataset_class = str(self.dataset_class)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MetricsDataset(MetricsObject):
    """
    A base object on which microscope-metrics runs the analysis
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/MetricsDataset"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/MetricsDataset"
    class_name: ClassVar[str] = "MetricsDataset"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MetricsDataset

    name: Union[str, MetricsDatasetName] = None
    input_data: Union[dict, MetaObject] = None
    microscope: Union[str, MicroscopeName] = None
    acquisition_start_datetime: Union[str, XSDDateTime] = None
    acquisition_end_datetime: Union[str, XSDDateTime] = None
    processed: Union[bool, Bool] = False
    output: Optional[Union[dict, MetaObject]] = None
    experimenter: Optional[Union[str, ExperimenterName]] = None
    acquisition_protocol: Optional[Union[str, ProtocolName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.microscope):
            self.MissingRequiredField("microscope")
        if not isinstance(self.microscope, MicroscopeName):
            self.microscope = MicroscopeName(self.microscope)

        if self._is_empty(self.acquisition_start_datetime):
            self.MissingRequiredField("acquisition_start_datetime")
        if not isinstance(self.acquisition_start_datetime, XSDDateTime):
            self.acquisition_start_datetime = XSDDateTime(self.acquisition_start_datetime)

        if self._is_empty(self.acquisition_end_datetime):
            self.MissingRequiredField("acquisition_end_datetime")
        if not isinstance(self.acquisition_end_datetime, XSDDateTime):
            self.acquisition_end_datetime = XSDDateTime(self.acquisition_end_datetime)

        if self._is_empty(self.processed):
            self.MissingRequiredField("processed")
        if not isinstance(self.processed, Bool):
            self.processed = Bool(self.processed)

        if self.experimenter is not None and not isinstance(self.experimenter, ExperimenterName):
            self.experimenter = ExperimenterName(self.experimenter)

        if self.acquisition_protocol is not None and not isinstance(self.acquisition_protocol, ProtocolName):
            self.acquisition_protocol = ProtocolName(self.acquisition_protocol)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Table(MetricsObject):
    """
    A microscope-metrics table
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Table"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Table"
    class_name: ClassVar[str] = "Table"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Table

    name: Union[str, TableName] = None
    columns: Union[dict[Union[str, ColumnName], Union[dict, "Column"]], list[Union[dict, "Column"]]] = empty_dict()
    table_data: Optional[Union[dict, MetaObject]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.columns):
            self.MissingRequiredField("columns")
        self._normalize_inlined_as_list(slot_name="columns", slot_type=Column, key_name="name", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FieldIlluminationDataset(MetricsDataset):
    """
    A field illumination dataset
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/FieldIlluminationDataset"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/FieldIlluminationDataset"
    class_name: ClassVar[str] = "FieldIlluminationDataset"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FieldIlluminationDataset

    name: Union[str, FieldIlluminationDatasetName] = None
    microscope: Union[str, MicroscopeName] = None
    acquisition_start_datetime: Union[str, XSDDateTime] = None
    acquisition_end_datetime: Union[str, XSDDateTime] = None
    input_data: Union[dict, FieldIlluminationInputData] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, FieldIlluminationInputParameters]] = None
    output: Optional[Union[dict, FieldIlluminationOutput]] = None
    sample: Optional[Union[str, HomogeneousFieldName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, FieldIlluminationDatasetName):
            self.name = FieldIlluminationDatasetName(self.name)

        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, FieldIlluminationInputData):
            self.input_data = FieldIlluminationInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, FieldIlluminationInputParameters):
            self.input_parameters = FieldIlluminationInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, FieldIlluminationOutput):
            self.output = FieldIlluminationOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, HomogeneousFieldName):
            self.sample = HomogeneousFieldName(self.sample)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PSFBeadsDataset(MetricsDataset):
    """
    A PSF beads dataset
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/PSFBeadsDataset"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/PSFBeadsDataset"
    class_name: ClassVar[str] = "PSFBeadsDataset"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PSFBeadsDataset

    name: Union[str, PSFBeadsDatasetName] = None
    microscope: Union[str, MicroscopeName] = None
    acquisition_start_datetime: Union[str, XSDDateTime] = None
    acquisition_end_datetime: Union[str, XSDDateTime] = None
    input_data: Union[dict, PSFBeadsInputData] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, PSFBeadsInputParameters]] = None
    output: Optional[Union[dict, PSFBeadsOutput]] = None
    sample: Optional[Union[str, PSFBeadsName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, PSFBeadsDatasetName):
            self.name = PSFBeadsDatasetName(self.name)

        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, PSFBeadsInputData):
            self.input_data = PSFBeadsInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, PSFBeadsInputParameters):
            self.input_parameters = PSFBeadsInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, PSFBeadsOutput):
            self.output = PSFBeadsOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, PSFBeadsName):
            self.sample = PSFBeadsName(self.sample)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CoRegistrationDataset(MetricsDataset):
    """
    A dataset containing the results of the coregistration analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/CoRegistrationDataset"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/CoRegistrationDataset"
    class_name: ClassVar[str] = "CoRegistrationDataset"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CoRegistrationDataset

    name: Union[str, CoRegistrationDatasetName] = None
    microscope: Union[str, MicroscopeName] = None
    acquisition_start_datetime: Union[str, XSDDateTime] = None
    acquisition_end_datetime: Union[str, XSDDateTime] = None
    input_data: Union[dict, CoRegistrationInputData] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, CoRegistrationInputParameters]] = None
    output: Optional[Union[dict, CoRegistrationOutput]] = None
    sample: Optional[Union[str, MultiWavelengthBeadsName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, CoRegistrationDatasetName):
            self.name = CoRegistrationDatasetName(self.name)

        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, CoRegistrationInputData):
            self.input_data = CoRegistrationInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, CoRegistrationInputParameters):
            self.input_parameters = CoRegistrationInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, CoRegistrationOutput):
            self.output = CoRegistrationOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, MultiWavelengthBeadsName):
            self.sample = MultiWavelengthBeadsName(self.sample)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LightSourcePowerDataset(MetricsDataset):
    """
    Power measurements dataset. A collection of power measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSourcePowerDataset"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSourcePowerDataset"
    class_name: ClassVar[str] = "LightSourcePowerDataset"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSourcePowerDataset

    name: Union[str, LightSourcePowerDatasetName] = None
    microscope: Union[str, MicroscopeName] = None
    acquisition_start_datetime: Union[str, XSDDateTime] = None
    acquisition_end_datetime: Union[str, XSDDateTime] = None
    input_data: Union[dict, LightSourcePowerInputData] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, LightSourcePowerInputParameters]] = None
    output: Optional[Union[dict, LightSourcePowerOutput]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, LightSourcePowerDatasetName):
            self.name = LightSourcePowerDatasetName(self.name)

        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, LightSourcePowerInputData):
            self.input_data = LightSourcePowerInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, LightSourcePowerInputParameters):
            self.input_parameters = LightSourcePowerInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, LightSourcePowerOutput):
            self.output = LightSourcePowerOutput(**as_dict(self.output))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StageDriftDataset(MetricsDataset):
    """
    A dataset containing the results of the StageDrift analysis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StageDriftDataset"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StageDriftDataset"
    class_name: ClassVar[str] = "StageDriftDataset"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StageDriftDataset

    name: Union[str, StageDriftDatasetName] = None
    microscope: Union[str, MicroscopeName] = None
    acquisition_start_datetime: Union[str, XSDDateTime] = None
    acquisition_end_datetime: Union[str, XSDDateTime] = None
    input_data: Union[dict, StageDriftInputData] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, StageDriftInputParameters]] = None
    output: Optional[Union[dict, StageDriftOutput]] = None
    sample: Optional[Union[str, NonPSFBeadsName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, StageDriftDatasetName):
            self.name = StageDriftDatasetName(self.name)

        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, StageDriftInputData):
            self.input_data = StageDriftInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, StageDriftInputParameters):
            self.input_parameters = StageDriftInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, StageDriftOutput):
            self.output = StageDriftOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, NonPSFBeadsName):
            self.sample = NonPSFBeadsName(self.sample)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserExperimentDataset(MetricsDataset):
    """
    A dataset of non-standardized microscope samples produced during regular operation of a research project.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/UserExperimentDataset"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/UserExperimentDataset"
    class_name: ClassVar[str] = "UserExperimentDataset"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.UserExperimentDataset

    name: Union[str, UserExperimentDatasetName] = None
    microscope: Union[str, MicroscopeName] = None
    acquisition_start_datetime: Union[str, XSDDateTime] = None
    acquisition_end_datetime: Union[str, XSDDateTime] = None
    input_data: Union[dict, UserExperimentInputData] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, UserExperimentInputParameters]] = None
    output: Optional[Union[dict, UserExperimentOutput]] = None
    sample: Optional[Union[str, UserExperimentName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, UserExperimentDatasetName):
            self.name = UserExperimentDatasetName(self.name)

        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, UserExperimentInputData):
            self.input_data = UserExperimentInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, UserExperimentInputParameters):
            self.input_parameters = UserExperimentInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, UserExperimentOutput):
            self.output = UserExperimentOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, UserExperimentName):
            self.sample = UserExperimentName(self.sample)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataReference(YAMLRoot):
    """
    A reference to a data resource
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/DataReference"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/DataReference"
    class_name: ClassVar[str] = "DataReference"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.DataReference

    data_uri: Optional[str] = None
    omero_host: Optional[str] = None
    omero_port: Optional[int] = None
    omero_object_type: Optional[Union[str, "OMEROObjectTypeEnum"]] = None
    omero_object_id: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.data_uri is not None and not isinstance(self.data_uri, str):
            self.data_uri = str(self.data_uri)

        if self.omero_host is not None and not isinstance(self.omero_host, str):
            self.omero_host = str(self.omero_host)

        if self.omero_port is not None and not isinstance(self.omero_port, int):
            self.omero_port = int(self.omero_port)

        if self.omero_object_type is not None and not isinstance(self.omero_object_type, OMEROObjectTypeEnum):
            self.omero_object_type = OMEROObjectTypeEnum(self.omero_object_type)

        if self.omero_object_id is not None and not isinstance(self.omero_object_id, int):
            self.omero_object_id = int(self.omero_object_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HasDataReference(YAMLRoot):
    """
    A mixim adding references to external data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/HasDataReference"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/HasDataReference"
    class_name: ClassVar[str] = "HasDataReference"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasDataReference

    data_reference: Optional[Union[dict, DataReference]] = None
    linked_references: Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.data_reference is not None and not isinstance(self.data_reference, DataReference):
            self.data_reference = DataReference(**as_dict(self.data_reference))

        if not isinstance(self.linked_references, list):
            self.linked_references = [self.linked_references] if self.linked_references is not None else []
        self.linked_references = [v if isinstance(v, DataReference) else DataReference(**as_dict(v)) for v in self.linked_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MicroscopeCollection(YAMLRoot):
    """
    A collection of microscopes
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/MicroscopeCollection"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/MicroscopeCollection"
    class_name: ClassVar[str] = "MicroscopeCollection"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MicroscopeCollection

    microscope_collection: Union[Union[str, MicroscopeName], list[Union[str, MicroscopeName]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.microscope_collection):
            self.MissingRequiredField("microscope_collection")
        if not isinstance(self.microscope_collection, list):
            self.microscope_collection = [self.microscope_collection] if self.microscope_collection is not None else []
        self.microscope_collection = [v if isinstance(v, MicroscopeName) else MicroscopeName(v) for v in self.microscope_collection]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Device(NamedObject):
    """
    An artefact or technical entity that provides one or more operational capabilities
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Device"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Device"
    class_name: ClassVar[str] = "Device"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Device

    name: Union[str, DeviceName] = None
    manufacturer: Optional[str] = None
    model: Optional[str] = None
    serial_number: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, DeviceName):
            self.name = DeviceName(self.name)

        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        if self.model is not None and not isinstance(self.model, str):
            self.model = str(self.model)

        if self.serial_number is not None and not isinstance(self.serial_number, str):
            self.serial_number = str(self.serial_number)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LightSource(Device):
    """
    A light source.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSource"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSource"
    class_name: ClassVar[str] = "LightSource"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSource

    name: Union[str, LightSourceName] = None
    wavelength_nm: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, LightSourceName):
            self.name = LightSourceName(self.name)

        if self.wavelength_nm is not None and not isinstance(self.wavelength_nm, float):
            self.wavelength_nm = float(self.wavelength_nm)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Instrument(Device):
    """
    A device specifically designed or configured to observe, measure, detect, analyse, or assess properties,
    phenomena, or processes.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Instrument"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Instrument"
    class_name: ClassVar[str] = "Instrument"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Instrument

    name: Union[str, InstrumentName] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, InstrumentName):
            self.name = InstrumentName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PowerMeter(Instrument):
    """
    A power meter used to measure the power of a light source.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerMeter"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerMeter"
    class_name: ClassVar[str] = "PowerMeter"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerMeter

    name: Union[str, PowerMeterName] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, PowerMeterName):
            self.name = PowerMeterName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Microscope(Instrument):
    """
    A microscope
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Microscope"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Microscope"
    class_name: ClassVar[str] = "Microscope"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Microscope

    name: Union[str, MicroscopeName] = None
    microscope_type: Optional[Union[Union[str, "MicroscopeTypeEnum"], list[Union[str, "MicroscopeTypeEnum"]]]] = empty_list()
    data_reference: Optional[Union[dict, DataReference]] = None
    linked_references: Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, MicroscopeName):
            self.name = MicroscopeName(self.name)

        if not isinstance(self.microscope_type, list):
            self.microscope_type = [self.microscope_type] if self.microscope_type is not None else []
        self.microscope_type = [v if isinstance(v, MicroscopeTypeEnum) else MicroscopeTypeEnum(v) for v in self.microscope_type]

        if self.data_reference is not None and not isinstance(self.data_reference, DataReference):
            self.data_reference = DataReference(**as_dict(self.data_reference))

        if not isinstance(self.linked_references, list):
            self.linked_references = [self.linked_references] if self.linked_references is not None else []
        self.linked_references = [v if isinstance(v, DataReference) else DataReference(**as_dict(v)) for v in self.linked_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Sample(NamedObject):
    """
    A sample is a standard physical object that is imaged by a microscope
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Sample"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Sample"
    class_name: ClassVar[str] = "Sample"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Sample

    name: Union[str, SampleName] = None
    preparation_protocol: Union[dict, "Protocol"] = None
    preparation_datetime: Optional[Union[str, XSDDateTime]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.preparation_protocol):
            self.MissingRequiredField("preparation_protocol")
        if not isinstance(self.preparation_protocol, Protocol):
            self.preparation_protocol = Protocol(**as_dict(self.preparation_protocol))

        if self.preparation_datetime is not None and not isinstance(self.preparation_datetime, XSDDateTime):
            self.preparation_datetime = XSDDateTime(self.preparation_datetime)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HomogeneousField(Sample):
    """
    An homogeneous field.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["samples/homogeneous_field/HomogeneousField"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:samples/homogeneous_field/HomogeneousField"
    class_name: ClassVar[str] = "HomogeneousField"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HomogeneousField

    name: Union[str, HomogeneousFieldName] = None
    preparation_protocol: Union[dict, "Protocol"] = None

@dataclass(repr=False)
class FluorescentHomogeneousThickField(HomogeneousField):
    """
    An homogeneous field with a fluorescent thick sample. Similar to the Chroma slides.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["samples/homogeneous_field/FluorescentHomogeneousThickField"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:samples/homogeneous_field/FluorescentHomogeneousThickField"
    class_name: ClassVar[str] = "FluorescentHomogeneousThickField"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FluorescentHomogeneousThickField

    name: Union[str, FluorescentHomogeneousThickFieldName] = None
    preparation_protocol: Union[dict, "Protocol"] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, FluorescentHomogeneousThickFieldName):
            self.name = FluorescentHomogeneousThickFieldName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FluorescentHomogeneousThinField(HomogeneousField):
    """
    An homogeneous field with a fluorescent thin sample. Similar to a dye thin layer.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["samples/homogeneous_field/FluorescentHomogeneousThinField"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:samples/homogeneous_field/FluorescentHomogeneousThinField"
    class_name: ClassVar[str] = "FluorescentHomogeneousThinField"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FluorescentHomogeneousThinField

    name: Union[str, FluorescentHomogeneousThinFieldName] = None
    preparation_protocol: Union[dict, "Protocol"] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, FluorescentHomogeneousThinFieldName):
            self.name = FluorescentHomogeneousThinFieldName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FLuorescentBeads(Sample):
    """
    A sample of fluorescent beads.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["samples/beads/FLuorescentBeads"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:samples/beads/FLuorescentBeads"
    class_name: ClassVar[str] = "FLuorescentBeads"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FLuorescentBeads

    name: Union[str, FLuorescentBeadsName] = None
    preparation_protocol: Union[dict, "Protocol"] = None
    bead_diameter_micron: float = None
    excitation_wavelengths_nm: Union[float, list[float]] = None
    emission_wavelengths_nm: Union[float, list[float]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.bead_diameter_micron):
            self.MissingRequiredField("bead_diameter_micron")
        if not isinstance(self.bead_diameter_micron, float):
            self.bead_diameter_micron = float(self.bead_diameter_micron)

        if self._is_empty(self.excitation_wavelengths_nm):
            self.MissingRequiredField("excitation_wavelengths_nm")
        if not isinstance(self.excitation_wavelengths_nm, list):
            self.excitation_wavelengths_nm = [self.excitation_wavelengths_nm] if self.excitation_wavelengths_nm is not None else []
        self.excitation_wavelengths_nm = [v if isinstance(v, float) else float(v) for v in self.excitation_wavelengths_nm]

        if self._is_empty(self.emission_wavelengths_nm):
            self.MissingRequiredField("emission_wavelengths_nm")
        if not isinstance(self.emission_wavelengths_nm, list):
            self.emission_wavelengths_nm = [self.emission_wavelengths_nm] if self.emission_wavelengths_nm is not None else []
        self.emission_wavelengths_nm = [v if isinstance(v, float) else float(v) for v in self.emission_wavelengths_nm]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MultiWavelengthBeads(FLuorescentBeads):
    """
    A sample of beads fluorescent in different wavelengths.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["samples/beads/MultiWavelengthBeads"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:samples/beads/MultiWavelengthBeads"
    class_name: ClassVar[str] = "MultiWavelengthBeads"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MultiWavelengthBeads

    name: Union[str, MultiWavelengthBeadsName] = None
    preparation_protocol: Union[dict, "Protocol"] = None
    bead_diameter_micron: float = None
    excitation_wavelengths_nm: Union[float, list[float]] = None
    emission_wavelengths_nm: Union[float, list[float]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, MultiWavelengthBeadsName):
            self.name = MultiWavelengthBeadsName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PSFBeads(FLuorescentBeads):
    """
    A sample of beads with subresolution size used for PSF estimation.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["samples/beads/PSFBeads"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:samples/beads/PSFBeads"
    class_name: ClassVar[str] = "PSFBeads"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PSFBeads

    name: Union[str, PSFBeadsName] = None
    preparation_protocol: Union[dict, "Protocol"] = None
    bead_diameter_micron: float = None
    excitation_wavelengths_nm: Union[float, list[float]] = None
    emission_wavelengths_nm: Union[float, list[float]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, PSFBeadsName):
            self.name = PSFBeadsName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NonPSFBeads(FLuorescentBeads):
    """
    A sample of beads without subresolution size.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["samples/beads/NonPSFBeads"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:samples/beads/NonPSFBeads"
    class_name: ClassVar[str] = "NonPSFBeads"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.NonPSFBeads

    name: Union[str, NonPSFBeadsName] = None
    preparation_protocol: Union[dict, "Protocol"] = None
    bead_diameter_micron: float = None
    excitation_wavelengths_nm: Union[float, list[float]] = None
    emission_wavelengths_nm: Union[float, list[float]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, NonPSFBeadsName):
            self.name = NonPSFBeadsName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LightSourcePower(Sample):
    """
    A sample providing measurements on light source power.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["samples/light_source_power/LightSourcePower"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:samples/light_source_power/LightSourcePower"
    class_name: ClassVar[str] = "LightSourcePower"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSourcePower

    name: Union[str, LightSourcePowerName] = None
    preparation_protocol: Union[dict, "Protocol"] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, LightSourcePowerName):
            self.name = LightSourcePowerName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserExperiment(Sample):
    """
    A non-standardized microscope sample produced during regular operation of a research project.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["samples/user_sample/UserExperiment"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:samples/user_sample/UserExperiment"
    class_name: ClassVar[str] = "UserExperiment"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.UserExperiment

    name: Union[str, UserExperimentName] = None
    preparation_protocol: Union[dict, "Protocol"] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, UserExperimentName):
            self.name = UserExperimentName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Protocol(NamedObject):
    """
    Set of instructions for preparing a sample or acquiring data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Protocol"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Protocol"
    class_name: ClassVar[str] = "Protocol"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Protocol

    name: Union[str, ProtocolName] = None
    version: str = None
    url: str = None
    authors: Optional[Union[Union[str, ExperimenterName], list[Union[str, ExperimenterName]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, ProtocolName):
            self.name = ProtocolName(self.name)

        if self._is_empty(self.version):
            self.MissingRequiredField("version")
        if not isinstance(self.version, str):
            self.version = str(self.version)

        if self._is_empty(self.url):
            self.MissingRequiredField("url")
        if not isinstance(self.url, str):
            self.url = str(self.url)

        if not isinstance(self.authors, list):
            self.authors = [self.authors] if self.authors is not None else []
        self.authors = [v if isinstance(v, ExperimenterName) else ExperimenterName(v) for v in self.authors]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Experimenter(NamedObject):
    """
    The person that performed the experiment or developed the protocol
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Experimenter"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Experimenter"
    class_name: ClassVar[str] = "Experimenter"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Experimenter

    name: Union[str, ExperimenterName] = None
    orcid: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, ExperimenterName):
            self.name = ExperimenterName(self.name)

        if self.orcid is not None and not isinstance(self.orcid, str):
            self.orcid = str(self.orcid)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Image(NamedObject):
    """
    A microscope-metrics image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Image"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Image"
    class_name: ClassVar[str] = "Image"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Image

    name: Union[str, ImageName] = None
    shape_x: int = None
    shape_y: int = None
    shape_z: int = 1
    shape_c: int = 1
    shape_t: int = 1
    acquisition_datetime: Optional[Union[str, XSDDateTime]] = None
    voxel_size_x_micron: Optional[float] = None
    voxel_size_y_micron: Optional[float] = None
    voxel_size_z_micron: Optional[float] = None
    time_series: Optional[Union[dict, "TimeSeries"]] = None
    channel_series: Optional[Union[dict, "ChannelSeries"]] = None
    source_images: Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]] = empty_list()
    array_data: Optional[Union[dict, MetaObject]] = None
    data_reference: Optional[Union[dict, DataReference]] = None
    linked_references: Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, ImageName):
            self.name = ImageName(self.name)

        if self._is_empty(self.shape_x):
            self.MissingRequiredField("shape_x")
        if not isinstance(self.shape_x, int):
            self.shape_x = int(self.shape_x)

        if self._is_empty(self.shape_y):
            self.MissingRequiredField("shape_y")
        if not isinstance(self.shape_y, int):
            self.shape_y = int(self.shape_y)

        if self._is_empty(self.shape_z):
            self.MissingRequiredField("shape_z")
        if not isinstance(self.shape_z, int):
            self.shape_z = int(self.shape_z)

        if self._is_empty(self.shape_c):
            self.MissingRequiredField("shape_c")
        if not isinstance(self.shape_c, int):
            self.shape_c = int(self.shape_c)

        if self._is_empty(self.shape_t):
            self.MissingRequiredField("shape_t")
        if not isinstance(self.shape_t, int):
            self.shape_t = int(self.shape_t)

        if self.acquisition_datetime is not None and not isinstance(self.acquisition_datetime, XSDDateTime):
            self.acquisition_datetime = XSDDateTime(self.acquisition_datetime)

        if self.voxel_size_x_micron is not None and not isinstance(self.voxel_size_x_micron, float):
            self.voxel_size_x_micron = float(self.voxel_size_x_micron)

        if self.voxel_size_y_micron is not None and not isinstance(self.voxel_size_y_micron, float):
            self.voxel_size_y_micron = float(self.voxel_size_y_micron)

        if self.voxel_size_z_micron is not None and not isinstance(self.voxel_size_z_micron, float):
            self.voxel_size_z_micron = float(self.voxel_size_z_micron)

        if self.time_series is not None and not isinstance(self.time_series, TimeSeries):
            self.time_series = TimeSeries(**as_dict(self.time_series))

        if self.channel_series is not None and not isinstance(self.channel_series, ChannelSeries):
            self.channel_series = ChannelSeries(**as_dict(self.channel_series))

        if not isinstance(self.source_images, list):
            self.source_images = [self.source_images] if self.source_images is not None else []
        self.source_images = [v if isinstance(v, DataReference) else DataReference(**as_dict(v)) for v in self.source_images]

        if self.data_reference is not None and not isinstance(self.data_reference, DataReference):
            self.data_reference = DataReference(**as_dict(self.data_reference))

        if not isinstance(self.linked_references, list):
            self.linked_references = [self.linked_references] if self.linked_references is not None else []
        self.linked_references = [v if isinstance(v, DataReference) else DataReference(**as_dict(v)) for v in self.linked_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ImageMask(Image):
    """
    A mask image. Either a binary image or a label image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/ImageMask"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/ImageMask"
    class_name: ClassVar[str] = "ImageMask"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ImageMask

    name: Union[str, ImageMaskName] = None
    shape_x: int = None
    shape_y: int = None
    shape_z: int = 1
    shape_c: int = 1
    shape_t: int = 1

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, ImageMaskName):
            self.name = ImageMaskName(self.name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class OrthogonalImage(Image):
    """
    An image that is orthogonal to the main image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/OrthogonalImage"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/OrthogonalImage"
    class_name: ClassVar[str] = "OrthogonalImage"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.OrthogonalImage

    name: Union[str, OrthogonalImageName] = None
    shape_x: int = None
    shape_y: int = None
    source_roi: Union[str, RoiName] = None
    axis: Union[str, "PlaneAxisEnum"] = None
    shape_z: int = 1
    shape_c: int = 1
    shape_t: int = 1

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, OrthogonalImageName):
            self.name = OrthogonalImageName(self.name)

        if self._is_empty(self.source_roi):
            self.MissingRequiredField("source_roi")
        if not isinstance(self.source_roi, RoiName):
            self.source_roi = RoiName(self.source_roi)

        if self._is_empty(self.axis):
            self.MissingRequiredField("axis")
        if not isinstance(self.axis, PlaneAxisEnum):
            self.axis = PlaneAxisEnum(self.axis)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ChannelSeries(YAMLRoot):
    """
    A series representing channels
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/ChannelSeries"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/ChannelSeries"
    class_name: ClassVar[str] = "ChannelSeries"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ChannelSeries

    channels: Union[Union[str, ChannelName], list[Union[str, ChannelName]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.channels):
            self.MissingRequiredField("channels")
        if not isinstance(self.channels, list):
            self.channels = [self.channels] if self.channels is not None else []
        self.channels = [v if isinstance(v, ChannelName) else ChannelName(v) for v in self.channels]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Channel(NamedObject):
    """
    A image channel
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Channel"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Channel"
    class_name: ClassVar[str] = "Channel"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Channel

    name: Union[str, ChannelName] = None
    excitation_wavelength_nm: Optional[float] = None
    emission_wavelength_nm: Optional[float] = None
    data_reference: Optional[Union[dict, DataReference]] = None
    linked_references: Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, ChannelName):
            self.name = ChannelName(self.name)

        if self.excitation_wavelength_nm is not None and not isinstance(self.excitation_wavelength_nm, float):
            self.excitation_wavelength_nm = float(self.excitation_wavelength_nm)

        if self.emission_wavelength_nm is not None and not isinstance(self.emission_wavelength_nm, float):
            self.emission_wavelength_nm = float(self.emission_wavelength_nm)

        if self.data_reference is not None and not isinstance(self.data_reference, DataReference):
            self.data_reference = DataReference(**as_dict(self.data_reference))

        if not isinstance(self.linked_references, list):
            self.linked_references = [self.linked_references] if self.linked_references is not None else []
        self.linked_references = [v if isinstance(v, DataReference) else DataReference(**as_dict(v)) for v in self.linked_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TimeSeries(YAMLRoot):
    """
    A series whose values represent time
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/TimeSeries"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/TimeSeries"
    class_name: ClassVar[str] = "TimeSeries"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TimeSeries

    time_points_sec: Union[float, list[float]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.time_points_sec):
            self.MissingRequiredField("time_points_sec")
        if not isinstance(self.time_points_sec, list):
            self.time_points_sec = [self.time_points_sec] if self.time_points_sec is not None else []
        self.time_points_sec = [v if isinstance(v, float) else float(v) for v in self.time_points_sec]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Column(NamedObject):
    """
    Attributes of a column
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Column"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Column"
    class_name: ClassVar[str] = "Column"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Column

    name: Union[str, ColumnName] = None
    data_type: str = "str"
    source_reference: Optional[Union[dict, DataReference]] = None
    values: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, ColumnName):
            self.name = ColumnName(self.name)

        if self._is_empty(self.data_type):
            self.MissingRequiredField("data_type")
        if not isinstance(self.data_type, str):
            self.data_type = str(self.data_type)

        if self.source_reference is not None and not isinstance(self.source_reference, DataReference):
            self.source_reference = DataReference(**as_dict(self.source_reference))

        if not isinstance(self.values, list):
            self.values = [self.values] if self.values is not None else []
        self.values = [v if isinstance(v, str) else str(v) for v in self.values]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SpaceCoordinate(YAMLRoot):
    """
    A coordinate in a space dimension
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/SpaceCoordinate"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/SpaceCoordinate"
    class_name: ClassVar[str] = "SpaceCoordinate"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.SpaceCoordinate

    value: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TimeCoordinate(YAMLRoot):
    """
    A coordinate in time
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/TimeCoordinate"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/TimeCoordinate"
    class_name: ClassVar[str] = "TimeCoordinate"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TimeCoordinate

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ChannelCoordinate(YAMLRoot):
    """
    A coordinate in a channel dimension
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/ChannelCoordinate"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/ChannelCoordinate"
    class_name: ClassVar[str] = "ChannelCoordinate"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ChannelCoordinate

    value: int = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Roi(NamedObject):
    """
    A ROI (Region Of Interest). Collection of shapes and an image to which they are applied
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Roi"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Roi"
    class_name: ClassVar[str] = "Roi"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Roi

    name: Union[str, RoiName] = None
    points: Optional[Union[dict[Union[str, PointName], Union[dict, "Point"]], list[Union[dict, "Point"]]]] = empty_dict()
    lines: Optional[Union[dict[Union[str, LineName], Union[dict, "Line"]], list[Union[dict, "Line"]]]] = empty_dict()
    rectangles: Optional[Union[dict[Union[str, RectangleName], Union[dict, "Rectangle"]], list[Union[dict, "Rectangle"]]]] = empty_dict()
    ellipses: Optional[Union[dict[Union[str, EllipseName], Union[dict, "Ellipse"]], list[Union[dict, "Ellipse"]]]] = empty_dict()
    polygons: Optional[Union[dict[Union[str, PolygonName], Union[dict, "Polygon"]], list[Union[dict, "Polygon"]]]] = empty_dict()
    masks: Optional[Union[dict[Union[str, MaskName], Union[dict, "Mask"]], list[Union[dict, "Mask"]]]] = empty_dict()
    data_reference: Optional[Union[dict, DataReference]] = None
    linked_references: Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, RoiName):
            self.name = RoiName(self.name)

        self._normalize_inlined_as_list(slot_name="points", slot_type=Point, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="lines", slot_type=Line, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="rectangles", slot_type=Rectangle, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="ellipses", slot_type=Ellipse, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="polygons", slot_type=Polygon, key_name="name", keyed=True)

        self._normalize_inlined_as_list(slot_name="masks", slot_type=Mask, key_name="name", keyed=True)

        if self.data_reference is not None and not isinstance(self.data_reference, DataReference):
            self.data_reference = DataReference(**as_dict(self.data_reference))

        if not isinstance(self.linked_references, list):
            self.linked_references = [self.linked_references] if self.linked_references is not None else []
        self.linked_references = [v if isinstance(v, DataReference) else DataReference(**as_dict(v)) for v in self.linked_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Shape(NamedObject):
    """
    A shape
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Shape"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Shape"
    class_name: ClassVar[str] = "Shape"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Shape

    name: Union[str, ShapeName] = None
    z_coord: Optional[Union[dict, SpaceCoordinate]] = None
    c_coord: Optional[Union[dict, ChannelCoordinate]] = None
    t_coord: Optional[Union[dict, TimeCoordinate]] = None
    fill_color: Optional[Union[dict, "Color"]] = None
    stroke_color: Optional[Union[dict, "Color"]] = None
    stroke_width: Optional[int] = 1

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.z_coord is not None and not isinstance(self.z_coord, SpaceCoordinate):
            self.z_coord = SpaceCoordinate(**as_dict(self.z_coord))

        if self.c_coord is not None and not isinstance(self.c_coord, ChannelCoordinate):
            self.c_coord = ChannelCoordinate(**as_dict(self.c_coord))

        if self.t_coord is not None and not isinstance(self.t_coord, TimeCoordinate):
            self.t_coord = TimeCoordinate(**as_dict(self.t_coord))

        if self.fill_color is not None and not isinstance(self.fill_color, Color):
            self.fill_color = Color(**as_dict(self.fill_color))

        if self.stroke_color is not None and not isinstance(self.stroke_color, Color):
            self.stroke_color = Color(**as_dict(self.stroke_color))

        if self.stroke_width is not None and not isinstance(self.stroke_width, int):
            self.stroke_width = int(self.stroke_width)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Point(Shape):
    """
    A point as defined by x and y coordinates
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Point"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Point"
    class_name: ClassVar[str] = "Point"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Point

    name: Union[str, PointName] = None
    x_coord: Union[dict, SpaceCoordinate] = None
    y_coord: Union[dict, SpaceCoordinate] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, PointName):
            self.name = PointName(self.name)

        if self._is_empty(self.x_coord):
            self.MissingRequiredField("x_coord")
        if not isinstance(self.x_coord, SpaceCoordinate):
            self.x_coord = SpaceCoordinate(**as_dict(self.x_coord))

        if self._is_empty(self.y_coord):
            self.MissingRequiredField("y_coord")
        if not isinstance(self.y_coord, SpaceCoordinate):
            self.y_coord = SpaceCoordinate(**as_dict(self.y_coord))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Line(Shape):
    """
    A line as defined by x1, y1, x2, y2 coordinates
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Line"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Line"
    class_name: ClassVar[str] = "Line"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Line

    name: Union[str, LineName] = None
    x1_coord: Union[dict, SpaceCoordinate] = None
    y1_coord: Union[dict, SpaceCoordinate] = None
    x2_coord: Union[dict, SpaceCoordinate] = None
    y2_coord: Union[dict, SpaceCoordinate] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, LineName):
            self.name = LineName(self.name)

        if self._is_empty(self.x1_coord):
            self.MissingRequiredField("x1_coord")
        if not isinstance(self.x1_coord, SpaceCoordinate):
            self.x1_coord = SpaceCoordinate(**as_dict(self.x1_coord))

        if self._is_empty(self.y1_coord):
            self.MissingRequiredField("y1_coord")
        if not isinstance(self.y1_coord, SpaceCoordinate):
            self.y1_coord = SpaceCoordinate(**as_dict(self.y1_coord))

        if self._is_empty(self.x2_coord):
            self.MissingRequiredField("x2_coord")
        if not isinstance(self.x2_coord, SpaceCoordinate):
            self.x2_coord = SpaceCoordinate(**as_dict(self.x2_coord))

        if self._is_empty(self.y2_coord):
            self.MissingRequiredField("y2_coord")
        if not isinstance(self.y2_coord, SpaceCoordinate):
            self.y2_coord = SpaceCoordinate(**as_dict(self.y2_coord))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Rectangle(Shape):
    """
    A rectangle as defined by x, y coordinates and width, height
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Rectangle"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Rectangle"
    class_name: ClassVar[str] = "Rectangle"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Rectangle

    name: Union[str, RectangleName] = None
    x_coord: Union[dict, SpaceCoordinate] = None
    y_coord: Union[dict, SpaceCoordinate] = None
    width: float = None
    height: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, RectangleName):
            self.name = RectangleName(self.name)

        if self._is_empty(self.x_coord):
            self.MissingRequiredField("x_coord")
        if not isinstance(self.x_coord, SpaceCoordinate):
            self.x_coord = SpaceCoordinate(**as_dict(self.x_coord))

        if self._is_empty(self.y_coord):
            self.MissingRequiredField("y_coord")
        if not isinstance(self.y_coord, SpaceCoordinate):
            self.y_coord = SpaceCoordinate(**as_dict(self.y_coord))

        if self._is_empty(self.width):
            self.MissingRequiredField("width")
        if not isinstance(self.width, float):
            self.width = float(self.width)

        if self._is_empty(self.height):
            self.MissingRequiredField("height")
        if not isinstance(self.height, float):
            self.height = float(self.height)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Ellipse(Shape):
    """
    An ellipse as defined by x, y coordinates and x and y radii
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Ellipse"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Ellipse"
    class_name: ClassVar[str] = "Ellipse"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Ellipse

    name: Union[str, EllipseName] = None
    x_coord: Union[dict, SpaceCoordinate] = None
    y_coord: Union[dict, SpaceCoordinate] = None
    width: float = None
    height: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, EllipseName):
            self.name = EllipseName(self.name)

        if self._is_empty(self.x_coord):
            self.MissingRequiredField("x_coord")
        if not isinstance(self.x_coord, SpaceCoordinate):
            self.x_coord = SpaceCoordinate(**as_dict(self.x_coord))

        if self._is_empty(self.y_coord):
            self.MissingRequiredField("y_coord")
        if not isinstance(self.y_coord, SpaceCoordinate):
            self.y_coord = SpaceCoordinate(**as_dict(self.y_coord))

        if self._is_empty(self.width):
            self.MissingRequiredField("width")
        if not isinstance(self.width, float):
            self.width = float(self.width)

        if self._is_empty(self.height):
            self.MissingRequiredField("height")
        if not isinstance(self.height, float):
            self.height = float(self.height)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Polygon(Shape):
    """
    A polygon as defined by a series of vertexes and a boolean to indicate if closed or not
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Polygon"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Polygon"
    class_name: ClassVar[str] = "Polygon"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Polygon

    name: Union[str, PolygonName] = None
    vertexes: Union[Union[dict, "Vertex"], list[Union[dict, "Vertex"]]] = None
    is_open: Union[bool, Bool] = False

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, PolygonName):
            self.name = PolygonName(self.name)

        if self._is_empty(self.vertexes):
            self.MissingRequiredField("vertexes")
        if not isinstance(self.vertexes, list):
            self.vertexes = [self.vertexes] if self.vertexes is not None else []
        self.vertexes = [v if isinstance(v, Vertex) else Vertex(**as_dict(v)) for v in self.vertexes]

        if self._is_empty(self.is_open):
            self.MissingRequiredField("is_open")
        if not isinstance(self.is_open, Bool):
            self.is_open = Bool(self.is_open)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Vertex(YAMLRoot):
    """
    A vertex as defined by x and y coordinates
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Vertex"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Vertex"
    class_name: ClassVar[str] = "Vertex"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Vertex

    x_coord: Union[dict, SpaceCoordinate] = None
    y_coord: Union[dict, SpaceCoordinate] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.x_coord):
            self.MissingRequiredField("x_coord")
        if not isinstance(self.x_coord, SpaceCoordinate):
            self.x_coord = SpaceCoordinate(**as_dict(self.x_coord))

        if self._is_empty(self.y_coord):
            self.MissingRequiredField("y_coord")
        if not isinstance(self.y_coord, SpaceCoordinate):
            self.y_coord = SpaceCoordinate(**as_dict(self.y_coord))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Mask(Shape):
    """
    A mask as defined by a boolean image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Mask"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Mask"
    class_name: ClassVar[str] = "Mask"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Mask

    name: Union[str, MaskName] = None
    x_coord: int = None
    y_coord: int = None
    mask: Optional[Union[str, ImageMaskName]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, MaskName):
            self.name = MaskName(self.name)

        if self._is_empty(self.x_coord):
            self.MissingRequiredField("x_coord")
        if not isinstance(self.x_coord, int):
            self.x_coord = int(self.x_coord)

        if self._is_empty(self.y_coord):
            self.MissingRequiredField("y_coord")
        if not isinstance(self.y_coord, int):
            self.y_coord = int(self.y_coord)

        if self.mask is not None and not isinstance(self.mask, ImageMaskName):
            self.mask = ImageMaskName(self.mask)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Color(YAMLRoot):
    """
    A color as defined by RGB values and an optional alpha value
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["limi/Color"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:limi/Color"
    class_name: ClassVar[str] = "Color"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Color

    r_value: int = 128
    g_value: int = 128
    b_value: int = 128
    alpha_value: Optional[int] = 255

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.r_value):
            self.MissingRequiredField("r_value")
        if not isinstance(self.r_value, int):
            self.r_value = int(self.r_value)

        if self._is_empty(self.g_value):
            self.MissingRequiredField("g_value")
        if not isinstance(self.g_value, int):
            self.g_value = int(self.g_value)

        if self._is_empty(self.b_value):
            self.MissingRequiredField("b_value")
        if not isinstance(self.b_value, int):
            self.b_value = int(self.b_value)

        if self.alpha_value is not None and not isinstance(self.alpha_value, int):
            self.alpha_value = int(self.alpha_value)

        super().__post_init__(**kwargs)


# Enumerations
class CommentTypesEnum(EnumDefinitionImpl):
    """
    The type of the comment
    """
    acuisition = PermissibleValue(
        text="acuisition",
        description="The comment is referring to the acquisition")
    processing = PermissibleValue(
        text="processing",
        description="The comment is referring to the processing")
    other = PermissibleValue(
        text="other",
        description="The comment is referring to something else")

    _defn = EnumDefinition(
        name="CommentTypesEnum",
        description="The type of the comment",
    )

class DomainEnum(EnumDefinitionImpl):
    """
    Enum describing the physical domain of the measurement
    """
    space = PermissibleValue(
        text="space",
        description="The physical space")
    time = PermissibleValue(
        text="time",
        description="The temporal domain")
    intensity = PermissibleValue(
        text="intensity",
        description="The light intensity domain")

    _defn = EnumDefinition(
        name="DomainEnum",
        description="Enum describing the physical domain of the measurement",
    )

class DimensionEnum(EnumDefinitionImpl):
    """
    Possible axis of measurement
    """
    x_axis = PermissibleValue(
        text="x_axis",
        description="The X axis")
    y_axis = PermissibleValue(
        text="y_axis",
        description="The Y axis")
    z_axis = PermissibleValue(
        text="z_axis",
        description="The Z axis")
    channel = PermissibleValue(
        text="channel",
        description="The C axis")
    time = PermissibleValue(
        text="time",
        description="The T axis")
    xy_plane = PermissibleValue(
        text="xy_plane",
        description="The XY plane")
    xz_plane = PermissibleValue(
        text="xz_plane",
        description="The XZ plane")
    yz_plane = PermissibleValue(
        text="yz_plane",
        description="The YZ plane")

    _defn = EnumDefinition(
        name="DimensionEnum",
        description="Possible axis of measurement",
    )

class AggregationMethodEnum(EnumDefinitionImpl):
    """
    Methods for data aggregation
    """
    mean = PermissibleValue(
        text="mean",
        description="The mean value")
    median = PermissibleValue(
        text="median",
        description="The median value")
    ratio = PermissibleValue(
        text="ratio",
        description="The ratio value")
    sum = PermissibleValue(
        text="sum",
        description="The sum value")
    max = PermissibleValue(
        text="max",
        description="The maximum value")
    min = PermissibleValue(
        text="min",
        description="The minimum value")
    std = PermissibleValue(
        text="std",
        description="The standard deviation of the mean")

    _defn = EnumDefinition(
        name="AggregationMethodEnum",
        description="Methods for data aggregation",
    )

class MeasuringLocationEnum(EnumDefinitionImpl):
    """
    The location at which the measurement was taken.
    """
    source_exit = PermissibleValue(
        text="source_exit",
        description="Power at the exit of the light source")
    fiber_exit = PermissibleValue(
        text="fiber_exit",
        description="Power at the exit of the fiber")
    objective_backfocal = PermissibleValue(
        text="objective_backfocal",
        description="Power at the back focal plane of the objective")
    objective_exit = PermissibleValue(
        text="objective_exit",
        description="Power at the exit of the objective")
    objective_focal = PermissibleValue(
        text="objective_focal",
        description="Power at the focal plane of the objective")
    other = PermissibleValue(
        text="other",
        description="Other location")

    _defn = EnumDefinition(
        name="MeasuringLocationEnum",
        description="The location at which the measurement was taken.",
    )

class PlaneAxisEnum(EnumDefinitionImpl):
    """
    The axis of the plane
    """
    xy_plane = PermissibleValue(
        text="xy_plane",
        description="The XY plane")
    xz_plane = PermissibleValue(
        text="xz_plane",
        description="The XZ plane")
    yz_plane = PermissibleValue(
        text="yz_plane",
        description="The YZ plane")

    _defn = EnumDefinition(
        name="PlaneAxisEnum",
        description="The axis of the plane",
    )

class MicroscopeTypeEnum(EnumDefinitionImpl):
    """
    The type of the microscope
    """
    widefield = PermissibleValue(
        text="widefield",
        description="A wide-field microscope")
    confocal = PermissibleValue(
        text="confocal",
        description="A confocal microscope")
    sted = PermissibleValue(
        text="sted",
        description="A STED microscope")
    sim_3d = PermissibleValue(
        text="sim_3d",
        description="A 3D-SIM microscope")
    other = PermissibleValue(
        text="other",
        description="Another type of microscope")

    _defn = EnumDefinition(
        name="MicroscopeTypeEnum",
        description="The type of the microscope",
    )

class OMEROObjectTypeEnum(EnumDefinitionImpl):
    """
    The type of the OMERO object
    """
    image = PermissibleValue(
        text="image",
        description="An image")
    channel = PermissibleValue(
        text="channel",
        description="A channel")
    dataset = PermissibleValue(
        text="dataset",
        description="A dataset")
    project = PermissibleValue(
        text="project",
        description="A project")
    experimentergroup = PermissibleValue(
        text="experimentergroup",
        description="A group")
    experimenter = PermissibleValue(
        text="experimenter",
        description="An experimenter")
    table = PermissibleValue(
        text="table",
        description="A table")
    key_values = PermissibleValue(
        text="key_values",
        description="A set of key-value pairs")
    tag = PermissibleValue(
        text="tag",
        description="A tag")
    comment = PermissibleValue(
        text="comment",
        description="A comment")
    roi = PermissibleValue(
        text="roi",
        description="A region of interest")
    fileannotation = PermissibleValue(
        text="fileannotation",
        description="A file")

    _defn = EnumDefinition(
        name="OMEROObjectTypeEnum",
        description="The type of the OMERO object",
    )

# Slots
class slots:
    pass

slots.input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.input_data, domain=None, range=Union[dict, MetaObject])

slots.output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.output, domain=None, range=Optional[Union[dict, MetaObject]])

slots.input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.input_parameters, domain=None, range=Optional[Union[dict, MetaObject]])

slots.sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sample, domain=None, range=Optional[Union[str, SampleName]])

slots.intensity_profiles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/intensity_profiles'], name="intensity_profiles", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/intensity_profiles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_profiles, domain=None, range=Optional[Union[dict[Union[str, TableName], Union[dict, Table]], list[Union[dict, Table]]]])

slots.bead_properties = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/bead_properties'], name="bead_properties", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/bead_properties'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.bead_properties, domain=None, range=Optional[Union[str, TableName]])

slots.image_properties = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/image_properties'], name="image_properties", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/image_properties'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image_properties, domain=None, range=Optional[Union[str, TableName]])

slots.analyzed_bead_centers = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/analyzed_bead_centers'], name="analyzed_bead_centers", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/analyzed_bead_centers'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.analyzed_bead_centers, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.considered_bead_centers_lateral_edge = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_bead_centers_lateral_edge'], name="considered_bead_centers_lateral_edge", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_bead_centers_lateral_edge'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bead_centers_lateral_edge, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.considered_bead_centers_self_proximity = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_bead_centers_self_proximity'], name="considered_bead_centers_self_proximity", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_bead_centers_self_proximity'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bead_centers_self_proximity, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.considered_bead_centers_axial_edge = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_bead_centers_axial_edge'], name="considered_bead_centers_axial_edge", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_bead_centers_axial_edge'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bead_centers_axial_edge, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.considered_bead_centers_outlier = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_bead_centers_outlier'], name="considered_bead_centers_outlier", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_bead_centers_outlier'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bead_centers_outlier, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.comment_collection = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/comment_collection'], name="comment_collection", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/comment_collection'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment_collection, domain=None, range=Optional[Union[Union[str, CommentName], list[Union[str, CommentName]]]])

slots.channel_nr = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/channel_nr'], name="channel_nr", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/channel_nr'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.channel_nr, domain=None, range=Optional[int])

slots.channel_name = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/channel_name'], name="channel_name", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/channel_name'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.channel_name, domain=None, range=Optional[str])

slots.min_lateral_distance_px = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/min_lateral_distance_px'], name="min_lateral_distance_px", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/min_lateral_distance_px'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.min_lateral_distance_px, domain=None, range=float)

slots.min_axial_distance_px = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/min_axial_distance_px'], name="min_axial_distance_px", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/min_axial_distance_px'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.min_axial_distance_px, domain=None, range=float)

slots.fitting_airy_r2_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/fitting_airy_r2_threshold'], name="fitting_airy_r2_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/fitting_airy_r2_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fitting_airy_r2_threshold, domain=None, range=float)

slots.fitting_gaussian_r2_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/fitting_gaussian_r2_threshold'], name="fitting_gaussian_r2_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/fitting_gaussian_r2_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fitting_gaussian_r2_threshold, domain=None, range=float)

slots.bit_depth = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/bit_depth'], name="bit_depth", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/bit_depth'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.bit_depth, domain=None, range=Optional[int])

slots.saturation_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/saturation_threshold'], name="saturation_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/saturation_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.saturation_threshold, domain=None, range=Optional[float])

slots.snr_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/snr_threshold'], name="snr_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/snr_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.snr_threshold, domain=None, range=float)

slots.sigma_min = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sigma_min'], name="sigma_min", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sigma_min'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sigma_min, domain=None, range=float)

slots.sigma_max = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sigma_max'], name="sigma_max", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sigma_max'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sigma_max, domain=None, range=float)

slots.sigma_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sigma_z'], name="sigma_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sigma_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sigma_z, domain=None, range=Optional[float])

slots.sigma_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sigma_y'], name="sigma_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sigma_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sigma_y, domain=None, range=Optional[float])

slots.sigma_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sigma_x'], name="sigma_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sigma_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sigma_x, domain=None, range=Optional[float])

slots.value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.value, domain=None, range=float)

slots.total_bead_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/total_bead_count'], name="total_bead_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/total_bead_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.total_bead_count, domain=None, range=Optional[int])

slots.considered_valid_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/considered_valid_count'], name="considered_valid_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/considered_valid_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_valid_count, domain=None, range=Optional[int])

slots.considered_lateral_edge_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/considered_lateral_edge_count'], name="considered_lateral_edge_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/considered_lateral_edge_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_lateral_edge_count, domain=None, range=Optional[int])

slots.considered_self_proximity_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/considered_self_proximity_count'], name="considered_self_proximity_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/considered_self_proximity_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_self_proximity_count, domain=None, range=Optional[int])

slots.considered_axial_edge_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/considered_axial_edge_count'], name="considered_axial_edge_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/considered_axial_edge_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_axial_edge_count, domain=None, range=Optional[int])

slots.considered_outlier_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/considered_outlier_count'], name="considered_outlier_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/considered_outlier_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_outlier_count, domain=None, range=Optional[int])

slots.measuring_location = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/measuring_location'], name="measuring_location", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/measuring_location'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.measuring_location, domain=None, range=Optional[Union[str, "MeasuringLocationEnum"]])

slots.linearity_required_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/linearity_required_measurements'], name="linearity_required_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/linearity_required_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.linearity_required_measurements, domain=None, range=Optional[int])

slots.short_term_stability_measurement_interval_seconds = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/short_term_stability_measurement_interval_seconds'], name="short_term_stability_measurement_interval_seconds", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/short_term_stability_measurement_interval_seconds'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.short_term_stability_measurement_interval_seconds, domain=None, range=Optional[float])

slots.short_term_stability_required_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/short_term_stability_required_measurements'], name="short_term_stability_required_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/short_term_stability_required_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.short_term_stability_required_measurements, domain=None, range=Optional[int])

slots.short_term_stability_required_integration_time_seconds = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/short_term_stability_required_integration_time_seconds'], name="short_term_stability_required_integration_time_seconds", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/short_term_stability_required_integration_time_seconds'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.short_term_stability_required_integration_time_seconds, domain=None, range=Optional[float])

slots.long_term_stability_measurement_interval_seconds = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/long_term_stability_measurement_interval_seconds'], name="long_term_stability_measurement_interval_seconds", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/long_term_stability_measurement_interval_seconds'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.long_term_stability_measurement_interval_seconds, domain=None, range=Optional[float])

slots.long_term_stability_required_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/long_term_stability_required_measurements'], name="long_term_stability_required_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/long_term_stability_required_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.long_term_stability_required_measurements, domain=None, range=Optional[int])

slots.long_term_stability_required_integration_time_seconds = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/long_term_stability_required_integration_time_seconds'], name="long_term_stability_required_integration_time_seconds", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/long_term_stability_required_integration_time_seconds'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.long_term_stability_required_integration_time_seconds, domain=None, range=Optional[float])

slots.x_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/x_coord'], name="x_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/x_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.x_coord, domain=None, range=Union[dict, SpaceCoordinate])

slots.y_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/y_coord'], name="y_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/y_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.y_coord, domain=None, range=Union[dict, SpaceCoordinate])

slots.width = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/width'], name="width", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/width'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.width, domain=None, range=float)

slots.height = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/height'], name="height", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/height'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.height, domain=None, range=float)

slots.comment__comment_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/comment_datetime'], name="comment__comment_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/comment_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment__comment_datetime, domain=None, range=Union[str, XSDDateTime])

slots.comment__author = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/author'], name="comment__author", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/author'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment__author, domain=None, range=Optional[Union[str, ExperimenterName]])

slots.comment__comment_type = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/comment_type'], name="comment__comment_type", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/comment_type'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment__comment_type, domain=None, range=Union[str, "CommentTypesEnum"])

slots.comment__text = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/text'], name="comment__text", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/text'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment__text, domain=None, range=str)

slots.metricsDatasetCollection__dataset_collection = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/dataset_collection'], name="metricsDatasetCollection__dataset_collection", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/dataset_collection'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDatasetCollection__dataset_collection, domain=None, range=Optional[Union[dict[Union[str, MetricsDatasetName], Union[dict, MetricsDataset]], list[Union[dict, MetricsDataset]]]])

slots.harmonizedMetricsDatasetCollection__dataset_class = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/dataset_class'], name="harmonizedMetricsDatasetCollection__dataset_class", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/dataset_class'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.harmonizedMetricsDatasetCollection__dataset_class, domain=None, range=str)

slots.metricsDataset__microscope = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/microscope'], name="metricsDataset__microscope", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/microscope'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDataset__microscope, domain=None, range=Union[str, MicroscopeName])

slots.metricsDataset__experimenter = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/experimenter'], name="metricsDataset__experimenter", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/experimenter'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDataset__experimenter, domain=None, range=Optional[Union[str, ExperimenterName]])

slots.metricsDataset__acquisition_protocol = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/acquisition_protocol'], name="metricsDataset__acquisition_protocol", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/acquisition_protocol'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDataset__acquisition_protocol, domain=None, range=Optional[Union[str, ProtocolName]])

slots.metricsDataset__acquisition_start_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/acquisition_start_datetime'], name="metricsDataset__acquisition_start_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/acquisition_start_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDataset__acquisition_start_datetime, domain=None, range=Union[str, XSDDateTime])

slots.metricsDataset__acquisition_end_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/acquisition_end_datetime'], name="metricsDataset__acquisition_end_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/acquisition_end_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDataset__acquisition_end_datetime, domain=None, range=Union[str, XSDDateTime])

slots.metricsDataset__processed = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/processed'], name="metricsDataset__processed", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/processed'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDataset__processed, domain=None, range=Union[bool, Bool])

slots.metricsOutput__processing_application = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/processing_application'], name="metricsOutput__processing_application", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/processing_application'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__processing_application, domain=None, range=Union[str, list[str]])

slots.metricsOutput__processing_version = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/processing_version'], name="metricsOutput__processing_version", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/processing_version'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__processing_version, domain=None, range=Union[str, list[str]])

slots.metricsOutput__processing_entity = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/processing_entity'], name="metricsOutput__processing_entity", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/processing_entity'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__processing_entity, domain=None, range=Optional[Union[str, list[str]]])

slots.metricsOutput__processing_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/processing_datetime'], name="metricsOutput__processing_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/processing_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__processing_datetime, domain=None, range=Union[str, XSDDateTime])

slots.metricsOutput__processing_log = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/processing_log'], name="metricsOutput__processing_log", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/processing_log'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__processing_log, domain=None, range=Optional[str])

slots.metricsOutput__warnings = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/warnings'], name="metricsOutput__warnings", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/warnings'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__warnings, domain=None, range=Optional[Union[str, list[str]]])

slots.metricsOutput__errors = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/errors'], name="metricsOutput__errors", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/errors'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__errors, domain=None, range=Optional[Union[str, list[str]]])

slots.metricsOutput__validated = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/validated'], name="metricsOutput__validated", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/validated'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__validated, domain=None, range=Union[bool, Bool])

slots.metricsOutput__validation_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/validation_datetime'], name="metricsOutput__validation_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/validation_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__validation_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.metricsOutput__measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/measurements'], name="metricsOutput__measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__measurements, domain=None, range=Optional[Union[Union[dict, MeasurementsSeries], list[Union[dict, MeasurementsSeries]]]])

slots.metricsOutput__comment = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/comment'], name="metricsOutput__comment", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/comment'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsOutput__comment, domain=None, range=Optional[Union[str, CommentName]])

slots.profilesIntensity__intensity_profiles_table = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/intensity_profiles_table'], name="profilesIntensity__intensity_profiles_table", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/intensity_profiles_table'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.profilesIntensity__intensity_profiles_table, domain=None, range=Optional[Union[str, TableName]])

slots.roiMeasurements__measurements_table = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/measurements_table'], name="roiMeasurements__measurements_table", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/measurements_table'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roiMeasurements__measurements_table, domain=None, range=Optional[Union[str, TableName]])

slots.table__columns = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/columns'], name="table__columns", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/columns'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.table__columns, domain=None, range=Union[dict[Union[str, ColumnName], Union[dict, Column]], list[Union[dict, Column]]])

slots.table__table_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/table_data'], name="table__table_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/table_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.table__table_data, domain=None, range=Optional[Union[dict, MetaObject]])

slots.measurementsSeries__measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/measurements'], name="measurementsSeries__measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.measurementsSeries__measurements, domain=None, range=Union[Union[dict, Measurement], list[Union[dict, Measurement]]])

slots.measurement__error = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/error'], name="measurement__error", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/error'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.measurement__error, domain=None, range=Optional[float])

slots.measurement__domain = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/domain'], name="measurement__domain", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/domain'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.measurement__domain, domain=None, range=Optional[Union[str, "DomainEnum"]])

slots.measurement__dimension = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/dimension'], name="measurement__dimension", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/dimension'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.measurement__dimension, domain=None, range=Optional[Union[str, "DimensionEnum"]])

slots.measurement__aggregation_method = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/aggregation_method'], name="measurement__aggregation_method", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/aggregation_method'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.measurement__aggregation_method, domain=None, range=Optional[Union[str, "AggregationMethodEnum"]])

slots.hasImage__image_name = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/image_name'], name="hasImage__image_name", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/image_name'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasImage__image_name, domain=None, range=Optional[str])

slots.hasImage__image_id = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/image_id'], name="hasImage__image_id", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/image_id'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasImage__image_id, domain=None, range=Optional[str])

slots.hasChannel__channel_name = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/channel_name'], name="hasChannel__channel_name", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/channel_name'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasChannel__channel_name, domain=None, range=str)

slots.hasChannel__channel_nr = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/channel_nr'], name="hasChannel__channel_nr", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/channel_nr'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasChannel__channel_nr, domain=None, range=int)

slots.hasChannel__ex_wavelength = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/ex_wavelength'], name="hasChannel__ex_wavelength", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/ex_wavelength'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasChannel__ex_wavelength, domain=None, range=Optional[int])

slots.hasChannel__em_wavelength = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/em_wavelength'], name="hasChannel__em_wavelength", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/em_wavelength'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasChannel__em_wavelength, domain=None, range=Optional[int])

slots.hasMeasuringInstrument__measuring_instrument = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/measuring_instrument'], name="hasMeasuringInstrument__measuring_instrument", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/measuring_instrument'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasMeasuringInstrument__measuring_instrument, domain=None, range=Union[str, InstrumentName])

slots.hasMeasuredDevice__measured_device = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/measured_device'], name="hasMeasuredDevice__measured_device", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/measured_device'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasMeasuredDevice__measured_device, domain=None, range=Union[str, DeviceName])

slots.fieldIlluminationInputData__field_illumination_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/field_illumination_images'], name="fieldIlluminationInputData__field_illumination_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/field_illumination_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationInputData__field_illumination_images, domain=None, range=Union[dict[Union[str, ImageName], Union[dict, Image]], list[Union[dict, Image]]])

slots.fieldIlluminationInputParameters__corner_fraction = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/corner_fraction'], name="fieldIlluminationInputParameters__corner_fraction", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/corner_fraction'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationInputParameters__corner_fraction, domain=None, range=float)

slots.fieldIlluminationInputParameters__sigma = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/sigma'], name="fieldIlluminationInputParameters__sigma", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/sigma'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationInputParameters__sigma, domain=None, range=float)

slots.fieldIlluminationOutput__roi_profiles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_profiles'], name="fieldIlluminationOutput__roi_profiles", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_profiles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_profiles, domain=None, range=Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]])

slots.fieldIlluminationOutput__roi_corners = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_corners'], name="fieldIlluminationOutput__roi_corners", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_corners'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_corners, domain=None, range=Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]])

slots.fieldIlluminationOutput__roi_centers_of_mass = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_centers_of_mass'], name="fieldIlluminationOutput__roi_centers_of_mass", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_centers_of_mass'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_centers_of_mass, domain=None, range=Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]])

slots.fieldIlluminationOutput__roi_centers_geometric = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_centers_geometric'], name="fieldIlluminationOutput__roi_centers_geometric", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_centers_geometric'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_centers_geometric, domain=None, range=Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]])

slots.fieldIlluminationOutput__roi_centers_fitted = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_centers_fitted'], name="fieldIlluminationOutput__roi_centers_fitted", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_centers_fitted'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_centers_fitted, domain=None, range=Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]])

slots.fieldIlluminationOutput__roi_centers_max_intensity = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_centers_max_intensity'], name="fieldIlluminationOutput__roi_centers_max_intensity", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_centers_max_intensity'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_centers_max_intensity, domain=None, range=Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]])

slots.fieldIlluminationOutput__roi_center_region = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_center_region'], name="fieldIlluminationOutput__roi_center_region", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_center_region'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_center_region, domain=None, range=Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]])

slots.pSFBeadsInputData__psf_beads_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/psf_beads_images'], name="pSFBeadsInputData__psf_beads_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/psf_beads_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsInputData__psf_beads_images, domain=None, range=Union[dict[Union[str, ImageName], Union[dict, Image]], list[Union[dict, Image]]])

slots.pSFBeadsInputParameters__intensity_robust_z_score_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_robust_z_score_threshold'], name="pSFBeadsInputParameters__intensity_robust_z_score_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_robust_z_score_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsInputParameters__intensity_robust_z_score_threshold, domain=None, range=float)

slots.pSFBeadsOutput__considered_bead_centers_z_fit_airy_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_z_fit_airy_quality'], name="pSFBeadsOutput__considered_bead_centers_z_fit_airy_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_z_fit_airy_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_z_fit_airy_quality, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_y_fit_airy_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_y_fit_airy_quality'], name="pSFBeadsOutput__considered_bead_centers_y_fit_airy_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_y_fit_airy_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_y_fit_airy_quality, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_x_fit_airy_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_x_fit_airy_quality'], name="pSFBeadsOutput__considered_bead_centers_x_fit_airy_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_x_fit_airy_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_x_fit_airy_quality, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_z_fit_gaussian_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_z_fit_gaussian_quality'], name="pSFBeadsOutput__considered_bead_centers_z_fit_gaussian_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_z_fit_gaussian_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_z_fit_gaussian_quality, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_y_fit_gaussian_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_y_fit_gaussian_quality'], name="pSFBeadsOutput__considered_bead_centers_y_fit_gaussian_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_y_fit_gaussian_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_y_fit_gaussian_quality, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_x_fit_gaussian_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_x_fit_gaussian_quality'], name="pSFBeadsOutput__considered_bead_centers_x_fit_gaussian_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_x_fit_gaussian_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_x_fit_gaussian_quality, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__bead_profiles_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/bead_profiles_z'], name="pSFBeadsOutput__bead_profiles_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/bead_profiles_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__bead_profiles_z, domain=None, range=Optional[Union[dict, Table]])

slots.pSFBeadsOutput__bead_profiles_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/bead_profiles_y'], name="pSFBeadsOutput__bead_profiles_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/bead_profiles_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__bead_profiles_y, domain=None, range=Optional[Union[dict, Table]])

slots.pSFBeadsOutput__bead_profiles_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/bead_profiles_x'], name="pSFBeadsOutput__bead_profiles_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/bead_profiles_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__bead_profiles_x, domain=None, range=Optional[Union[dict, Table]])

slots.pSFBeadsOutput__average_bead = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead'], name="pSFBeadsOutput__average_bead", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__average_bead, domain=None, range=Optional[Union[dict, Image]])

slots.coRegistrationInputData__multiwavelength_beads_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/multiwavelength_beads_images'], name="coRegistrationInputData__multiwavelength_beads_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/multiwavelength_beads_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.coRegistrationInputData__multiwavelength_beads_images, domain=None, range=Union[dict[Union[str, ImageName], Union[dict, Image]], list[Union[dict, Image]]])

slots.coRegistrationInputParameters__reference_channel_nr = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/reference_channel_nr'], name="coRegistrationInputParameters__reference_channel_nr", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/reference_channel_nr'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.coRegistrationInputParameters__reference_channel_nr, domain=None, range=int)

slots.coRegistrationInputParameters__robust_z_score_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/robust_z_score_threshold'], name="coRegistrationInputParameters__robust_z_score_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/robust_z_score_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.coRegistrationInputParameters__robust_z_score_threshold, domain=None, range=float)

slots.lightSourcePowerInputData__power_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_measurements'], name="lightSourcePowerInputData__power_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.lightSourcePowerInputData__power_measurements, domain=None, range=Union[Union[dict, PowerMeasurement], list[Union[dict, PowerMeasurement]]])

slots.powerMeasurement__measurement_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/measurement_datetime'], name="powerMeasurement__measurement_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/measurement_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.powerMeasurement__measurement_datetime, domain=None, range=Union[str, XSDDateTime])

slots.powerMeasurement__light_source = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/light_source'], name="powerMeasurement__light_source", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/light_source'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.powerMeasurement__light_source, domain=None, range=Optional[Union[str, LightSourceName]])

slots.powerMeasurement__power_meter = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_meter'], name="powerMeasurement__power_meter", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_meter'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.powerMeasurement__power_meter, domain=None, range=Optional[str])

slots.powerMeasurement__power_set_point = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_set_point'], name="powerMeasurement__power_set_point", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_set_point'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.powerMeasurement__power_set_point, domain=None, range=Optional[float])

slots.powerMeasurement__power_mw = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_mw'], name="powerMeasurement__power_mw", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_mw'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.powerMeasurement__power_mw, domain=None, range=Optional[float])

slots.powerMeasurement__integration_time_seconds = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/integration_time_seconds'], name="powerMeasurement__integration_time_seconds", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/integration_time_seconds'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.powerMeasurement__integration_time_seconds, domain=None, range=Optional[float])

slots.lightSource__wavelength_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/wavelength_nm'], name="lightSource__wavelength_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/wavelength_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.lightSource__wavelength_nm, domain=None, range=Optional[float])

slots.stageDriftInputData__beads_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/beads_images'], name="stageDriftInputData__beads_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/beads_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.stageDriftInputData__beads_images, domain=None, range=Union[Union[str, ImageName], list[Union[str, ImageName]]])

slots.stageDriftInputData__analysis_rois = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/analysis_rois'], name="stageDriftInputData__analysis_rois", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/analysis_rois'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.stageDriftInputData__analysis_rois, domain=None, range=Optional[Union[Union[str, RoiName], list[Union[str, RoiName]]]])

slots.stageDriftInputParameters__reference_frame_nr = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/reference_frame_nr'], name="stageDriftInputParameters__reference_frame_nr", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/reference_frame_nr'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.stageDriftInputParameters__reference_frame_nr, domain=None, range=int)

slots.stageDriftOutput__mean_square_displacements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/mean_square_displacements'], name="stageDriftOutput__mean_square_displacements", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/mean_square_displacements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.stageDriftOutput__mean_square_displacements, domain=None, range=Optional[Union[str, TableName]])

slots.userExperimentInputData__user_experiment_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/user_experiment_images'], name="userExperimentInputData__user_experiment_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/user_experiment_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.userExperimentInputData__user_experiment_images, domain=None, range=Union[dict[Union[str, ImageName], Union[dict, Image]], list[Union[dict, Image]]])

slots.userExperimentInputData__orthogonal_rois = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/orthogonal_rois'], name="userExperimentInputData__orthogonal_rois", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/orthogonal_rois'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.userExperimentInputData__orthogonal_rois, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.userExperimentInputData__profile_rois = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/profile_rois'], name="userExperimentInputData__profile_rois", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/profile_rois'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.userExperimentInputData__profile_rois, domain=None, range=Optional[Union[dict[Union[str, RoiName], Union[dict, Roi]], list[Union[dict, Roi]]]])

slots.userExperimentOutput__orthogonal_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/orthogonal_images'], name="userExperimentOutput__orthogonal_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/orthogonal_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.userExperimentOutput__orthogonal_images, domain=None, range=Optional[Union[dict[Union[str, OrthogonalImageName], Union[dict, OrthogonalImage]], list[Union[dict, OrthogonalImage]]]])

slots.userExperimentOutput__fft_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/fft_images'], name="userExperimentOutput__fft_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/fft_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.userExperimentOutput__fft_images, domain=None, range=Optional[Union[dict[Union[str, ImageName], Union[dict, Image]], list[Union[dict, Image]]]])

slots.fLuorescentBeads__bead_diameter_micron = Slot(uri=MICROSCOPEMETRICS_SCHEMA['samples/beads/bead_diameter_micron'], name="fLuorescentBeads__bead_diameter_micron", curie=MICROSCOPEMETRICS_SCHEMA.curie('samples/beads/bead_diameter_micron'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fLuorescentBeads__bead_diameter_micron, domain=None, range=float)

slots.fLuorescentBeads__excitation_wavelengths_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['samples/beads/excitation_wavelengths_nm'], name="fLuorescentBeads__excitation_wavelengths_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('samples/beads/excitation_wavelengths_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fLuorescentBeads__excitation_wavelengths_nm, domain=None, range=Union[float, list[float]])

slots.fLuorescentBeads__emission_wavelengths_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['samples/beads/emission_wavelengths_nm'], name="fLuorescentBeads__emission_wavelengths_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('samples/beads/emission_wavelengths_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fLuorescentBeads__emission_wavelengths_nm, domain=None, range=Union[float, list[float]])

slots.namedObject__name = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/name'], name="namedObject__name", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/name'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.namedObject__name, domain=None, range=URIRef)

slots.namedObject__description = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/description'], name="namedObject__description", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/description'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.namedObject__description, domain=None, range=Optional[str])

slots.dataReference__data_uri = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/data_uri'], name="dataReference__data_uri", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/data_uri'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.dataReference__data_uri, domain=None, range=Optional[str])

slots.dataReference__omero_host = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/omero_host'], name="dataReference__omero_host", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/omero_host'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.dataReference__omero_host, domain=None, range=Optional[str])

slots.dataReference__omero_port = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/omero_port'], name="dataReference__omero_port", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/omero_port'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.dataReference__omero_port, domain=None, range=Optional[int])

slots.dataReference__omero_object_type = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/omero_object_type'], name="dataReference__omero_object_type", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/omero_object_type'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.dataReference__omero_object_type, domain=None, range=Optional[Union[str, "OMEROObjectTypeEnum"]])

slots.dataReference__omero_object_id = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/omero_object_id'], name="dataReference__omero_object_id", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/omero_object_id'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.dataReference__omero_object_id, domain=None, range=Optional[int])

slots.hasDataReference__data_reference = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/data_reference'], name="hasDataReference__data_reference", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/data_reference'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasDataReference__data_reference, domain=None, range=Optional[Union[dict, DataReference]])

slots.hasDataReference__linked_references = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/linked_references'], name="hasDataReference__linked_references", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/linked_references'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.hasDataReference__linked_references, domain=None, range=Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]])

slots.microscopeCollection__microscope_collection = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/microscope_collection'], name="microscopeCollection__microscope_collection", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/microscope_collection'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.microscopeCollection__microscope_collection, domain=None, range=Union[Union[str, MicroscopeName], list[Union[str, MicroscopeName]]])

slots.device__manufacturer = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/manufacturer'], name="device__manufacturer", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/manufacturer'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.device__manufacturer, domain=None, range=Optional[str])

slots.device__model = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/model'], name="device__model", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/model'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.device__model, domain=None, range=Optional[str])

slots.device__serial_number = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/serial_number'], name="device__serial_number", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/serial_number'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.device__serial_number, domain=None, range=Optional[str])

slots.microscope__microscope_type = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/microscope_type'], name="microscope__microscope_type", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/microscope_type'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.microscope__microscope_type, domain=None, range=Optional[Union[Union[str, "MicroscopeTypeEnum"], list[Union[str, "MicroscopeTypeEnum"]]]])

slots.sample__preparation_protocol = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/preparation_protocol'], name="sample__preparation_protocol", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/preparation_protocol'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sample__preparation_protocol, domain=None, range=Union[dict, Protocol])

slots.sample__preparation_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/preparation_datetime'], name="sample__preparation_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/preparation_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sample__preparation_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.protocol__version = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/version'], name="protocol__version", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/version'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.protocol__version, domain=None, range=str)

slots.protocol__authors = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/authors'], name="protocol__authors", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/authors'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.protocol__authors, domain=None, range=Optional[Union[Union[str, ExperimenterName], list[Union[str, ExperimenterName]]]])

slots.protocol__url = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/url'], name="protocol__url", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/url'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.protocol__url, domain=None, range=str)

slots.experimenter__orcid = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/orcid'], name="experimenter__orcid", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/orcid'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.experimenter__orcid, domain=None, range=Optional[str])

slots.image__acquisition_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/acquisition_datetime'], name="image__acquisition_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/acquisition_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__acquisition_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.image__voxel_size_x_micron = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/voxel_size_x_micron'], name="image__voxel_size_x_micron", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/voxel_size_x_micron'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__voxel_size_x_micron, domain=None, range=Optional[float])

slots.image__voxel_size_y_micron = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/voxel_size_y_micron'], name="image__voxel_size_y_micron", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/voxel_size_y_micron'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__voxel_size_y_micron, domain=None, range=Optional[float])

slots.image__voxel_size_z_micron = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/voxel_size_z_micron'], name="image__voxel_size_z_micron", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/voxel_size_z_micron'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__voxel_size_z_micron, domain=None, range=Optional[float])

slots.image__shape_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/shape_x'], name="image__shape_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/shape_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__shape_x, domain=None, range=int)

slots.image__shape_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/shape_y'], name="image__shape_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/shape_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__shape_y, domain=None, range=int)

slots.image__shape_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/shape_z'], name="image__shape_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/shape_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__shape_z, domain=None, range=int)

slots.image__shape_c = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/shape_c'], name="image__shape_c", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/shape_c'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__shape_c, domain=None, range=int)

slots.image__shape_t = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/shape_t'], name="image__shape_t", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/shape_t'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__shape_t, domain=None, range=int)

slots.image__time_series = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/time_series'], name="image__time_series", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/time_series'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__time_series, domain=None, range=Optional[Union[dict, TimeSeries]])

slots.image__channel_series = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/channel_series'], name="image__channel_series", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/channel_series'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__channel_series, domain=None, range=Optional[Union[dict, ChannelSeries]])

slots.image__source_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/source_images'], name="image__source_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/source_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__source_images, domain=None, range=Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]])

slots.image__array_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/array_data'], name="image__array_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/array_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image__array_data, domain=None, range=Optional[Union[dict, MetaObject]])

slots.orthogonalImage__source_roi = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/source_roi'], name="orthogonalImage__source_roi", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/source_roi'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.orthogonalImage__source_roi, domain=None, range=Union[str, RoiName])

slots.orthogonalImage__axis = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/axis'], name="orthogonalImage__axis", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/axis'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.orthogonalImage__axis, domain=None, range=Union[str, "PlaneAxisEnum"])

slots.channelSeries__channels = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/channels'], name="channelSeries__channels", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/channels'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.channelSeries__channels, domain=None, range=Union[Union[str, ChannelName], list[Union[str, ChannelName]]])

slots.channel__excitation_wavelength_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/excitation_wavelength_nm'], name="channel__excitation_wavelength_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/excitation_wavelength_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.channel__excitation_wavelength_nm, domain=None, range=Optional[float])

slots.channel__emission_wavelength_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/emission_wavelength_nm'], name="channel__emission_wavelength_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/emission_wavelength_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.channel__emission_wavelength_nm, domain=None, range=Optional[float])

slots.timeSeries__time_points_sec = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/time_points_sec'], name="timeSeries__time_points_sec", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/time_points_sec'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.timeSeries__time_points_sec, domain=None, range=Union[float, list[float]])

slots.column__source_reference = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/source_reference'], name="column__source_reference", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/source_reference'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.column__source_reference, domain=None, range=Optional[Union[dict, DataReference]])

slots.column__data_type = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/data_type'], name="column__data_type", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/data_type'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.column__data_type, domain=None, range=str)

slots.column__values = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/values'], name="column__values", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/values'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.column__values, domain=None, range=Optional[Union[str, list[str]]])

slots.spaceCoordinate__value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/value'], name="spaceCoordinate__value", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.spaceCoordinate__value, domain=None, range=float)

slots.timeCoordinate__value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/value'], name="timeCoordinate__value", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.timeCoordinate__value, domain=None, range=int)

slots.channelCoordinate__value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/value'], name="channelCoordinate__value", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.channelCoordinate__value, domain=None, range=int)

slots.roi__points = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/points'], name="roi__points", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/points'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__points, domain=None, range=Optional[Union[dict[Union[str, PointName], Union[dict, Point]], list[Union[dict, Point]]]])

slots.roi__lines = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/lines'], name="roi__lines", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/lines'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__lines, domain=None, range=Optional[Union[dict[Union[str, LineName], Union[dict, Line]], list[Union[dict, Line]]]])

slots.roi__rectangles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/rectangles'], name="roi__rectangles", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/rectangles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__rectangles, domain=None, range=Optional[Union[dict[Union[str, RectangleName], Union[dict, Rectangle]], list[Union[dict, Rectangle]]]])

slots.roi__ellipses = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/ellipses'], name="roi__ellipses", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/ellipses'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__ellipses, domain=None, range=Optional[Union[dict[Union[str, EllipseName], Union[dict, Ellipse]], list[Union[dict, Ellipse]]]])

slots.roi__polygons = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/polygons'], name="roi__polygons", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/polygons'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__polygons, domain=None, range=Optional[Union[dict[Union[str, PolygonName], Union[dict, Polygon]], list[Union[dict, Polygon]]]])

slots.roi__masks = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/masks'], name="roi__masks", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/masks'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__masks, domain=None, range=Optional[Union[dict[Union[str, MaskName], Union[dict, Mask]], list[Union[dict, Mask]]]])

slots.shape__z_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/z_coord'], name="shape__z_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/z_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape__z_coord, domain=None, range=Optional[Union[dict, SpaceCoordinate]])

slots.shape__c_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/c_coord'], name="shape__c_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/c_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape__c_coord, domain=None, range=Optional[Union[dict, ChannelCoordinate]])

slots.shape__t_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/t_coord'], name="shape__t_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/t_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape__t_coord, domain=None, range=Optional[Union[dict, TimeCoordinate]])

slots.shape__fill_color = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/fill_color'], name="shape__fill_color", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/fill_color'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape__fill_color, domain=None, range=Optional[Union[dict, Color]])

slots.shape__stroke_color = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/stroke_color'], name="shape__stroke_color", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/stroke_color'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape__stroke_color, domain=None, range=Optional[Union[dict, Color]])

slots.shape__stroke_width = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/stroke_width'], name="shape__stroke_width", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/stroke_width'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape__stroke_width, domain=None, range=Optional[int])

slots.line__x1_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/x1_coord'], name="line__x1_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/x1_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.line__x1_coord, domain=None, range=Union[dict, SpaceCoordinate])

slots.line__y1_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/y1_coord'], name="line__y1_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/y1_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.line__y1_coord, domain=None, range=Union[dict, SpaceCoordinate])

slots.line__x2_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/x2_coord'], name="line__x2_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/x2_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.line__x2_coord, domain=None, range=Union[dict, SpaceCoordinate])

slots.line__y2_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/y2_coord'], name="line__y2_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/y2_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.line__y2_coord, domain=None, range=Union[dict, SpaceCoordinate])

slots.polygon__vertexes = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/vertexes'], name="polygon__vertexes", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/vertexes'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.polygon__vertexes, domain=None, range=Union[Union[dict, Vertex], list[Union[dict, Vertex]]])

slots.polygon__is_open = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/is_open'], name="polygon__is_open", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/is_open'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.polygon__is_open, domain=None, range=Union[bool, Bool])

slots.mask__mask = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/mask'], name="mask__mask", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/mask'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.mask__mask, domain=None, range=Optional[Union[str, ImageMaskName]])

slots.color__r_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/r_value'], name="color__r_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/r_value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.color__r_value, domain=None, range=int)

slots.color__g_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/g_value'], name="color__g_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/g_value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.color__g_value, domain=None, range=int)

slots.color__b_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/b_value'], name="color__b_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/b_value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.color__b_value, domain=None, range=int)

slots.color__alpha_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/alpha_value'], name="color__alpha_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/alpha_value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.color__alpha_value, domain=None, range=Optional[int])

slots.TotalBeadCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="TotalBeadCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.TotalBeadCount_value, domain=TotalBeadCount, range=int)

slots.ConsideredValidCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredValidCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredValidCount_value, domain=ConsideredValidCount, range=int)

slots.ConsideredLateralEdgeCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredLateralEdgeCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredLateralEdgeCount_value, domain=ConsideredLateralEdgeCount, range=int)

slots.ConsideredSelfProximityCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredSelfProximityCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredSelfProximityCount_value, domain=ConsideredSelfProximityCount, range=int)

slots.ConsideredAxialEdgeCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredAxialEdgeCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredAxialEdgeCount_value, domain=ConsideredAxialEdgeCount, range=int)

slots.ConsideredOutlierCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredOutlierCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredOutlierCount_value, domain=ConsideredOutlierCount, range=int)

slots.FieldIlluminationDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="FieldIlluminationDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationDataset_input_data, domain=FieldIlluminationDataset, range=Union[dict, FieldIlluminationInputData])

slots.FieldIlluminationDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="FieldIlluminationDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationDataset_input_parameters, domain=FieldIlluminationDataset, range=Optional[Union[dict, FieldIlluminationInputParameters]])

slots.FieldIlluminationDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="FieldIlluminationDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationDataset_output, domain=FieldIlluminationDataset, range=Optional[Union[dict, FieldIlluminationOutput]])

slots.FieldIlluminationDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="FieldIlluminationDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationDataset_sample, domain=FieldIlluminationDataset, range=Optional[Union[str, HomogeneousFieldName]])

slots.FieldIlluminationInputParameters_saturation_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/saturation_threshold'], name="FieldIlluminationInputParameters_saturation_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/saturation_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationInputParameters_saturation_threshold, domain=FieldIlluminationInputParameters, range=float)

slots.FieldIlluminationOutput_intensity_profiles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/intensity_profiles'], name="FieldIlluminationOutput_intensity_profiles", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/intensity_profiles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationOutput_intensity_profiles, domain=FieldIlluminationOutput, range=Optional[Union[dict[Union[str, TableName], Union[dict, "Table"]], list[Union[dict, "Table"]]]])

slots.CenterRegionIntensityFraction_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterRegionIntensityFraction_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterRegionIntensityFraction_value, domain=CenterRegionIntensityFraction, range=float)

slots.CenterRegionAreaFraction_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterRegionAreaFraction_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterRegionAreaFraction_value, domain=CenterRegionAreaFraction, range=float)

slots.CenterOfMassYRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterOfMassYRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterOfMassYRelative_value, domain=CenterOfMassYRelative, range=float)

slots.CenterOfMassXRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterOfMassXRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterOfMassXRelative_value, domain=CenterOfMassXRelative, range=float)

slots.CenterOfMassDistanceRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterOfMassDistanceRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterOfMassDistanceRelative_value, domain=CenterOfMassDistanceRelative, range=float)

slots.CenterGeometricYRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterGeometricYRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterGeometricYRelative_value, domain=CenterGeometricYRelative, range=float)

slots.CenterGeometricXRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterGeometricXRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterGeometricXRelative_value, domain=CenterGeometricXRelative, range=float)

slots.CenterGeometricDistanceRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterGeometricDistanceRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterGeometricDistanceRelative_value, domain=CenterGeometricDistanceRelative, range=float)

slots.CenterFittedYRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterFittedYRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterFittedYRelative_value, domain=CenterFittedYRelative, range=float)

slots.CenterFittedXRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterFittedXRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterFittedXRelative_value, domain=CenterFittedXRelative, range=float)

slots.CenterFittedDistanceRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="CenterFittedDistanceRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CenterFittedDistanceRelative_value, domain=CenterFittedDistanceRelative, range=float)

slots.MaxMinIntensityRatio_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="MaxMinIntensityRatio_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.MaxMinIntensityRatio_value, domain=MaxMinIntensityRatio, range=float)

slots.MeanCornerIntensityRatio_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="MeanCornerIntensityRatio_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.MeanCornerIntensityRatio_value, domain=MeanCornerIntensityRatio, range=float)

slots.MinCornerIntensityRatio_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="MinCornerIntensityRatio_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.MinCornerIntensityRatio_value, domain=MinCornerIntensityRatio, range=float)

slots.MaxIntensityPosYRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="MaxIntensityPosYRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.MaxIntensityPosYRelative_value, domain=MaxIntensityPosYRelative, range=float)

slots.MaxIntensityPosXRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="MaxIntensityPosXRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.MaxIntensityPosXRelative_value, domain=MaxIntensityPosXRelative, range=float)

slots.MaxIntensityDistanceRelative_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="MaxIntensityDistanceRelative_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.MaxIntensityDistanceRelative_value, domain=MaxIntensityDistanceRelative, range=float)

slots.PSFBeadsDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="PSFBeadsDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PSFBeadsDataset_input_data, domain=PSFBeadsDataset, range=Union[dict, PSFBeadsInputData])

slots.PSFBeadsDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="PSFBeadsDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PSFBeadsDataset_input_parameters, domain=PSFBeadsDataset, range=Optional[Union[dict, PSFBeadsInputParameters]])

slots.PSFBeadsDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="PSFBeadsDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PSFBeadsDataset_output, domain=PSFBeadsDataset, range=Optional[Union[dict, PSFBeadsOutput]])

slots.PSFBeadsDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="PSFBeadsDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PSFBeadsDataset_sample, domain=PSFBeadsDataset, range=Optional[Union[str, PSFBeadsName]])

slots.ConsideredIntensityStdOutlierCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredIntensityStdOutlierCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredIntensityStdOutlierCount_value, domain=ConsideredIntensityStdOutlierCount, range=int)

slots.ConsideredBadFitAiryZCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredBadFitAiryZCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitAiryZCount_value, domain=ConsideredBadFitAiryZCount, range=int)

slots.ConsideredBadFitAiryYCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredBadFitAiryYCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitAiryYCount_value, domain=ConsideredBadFitAiryYCount, range=int)

slots.ConsideredBadFitAiryXCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredBadFitAiryXCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitAiryXCount_value, domain=ConsideredBadFitAiryXCount, range=int)

slots.ConsideredBadFitGaussianZCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredBadFitGaussianZCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitGaussianZCount_value, domain=ConsideredBadFitGaussianZCount, range=int)

slots.ConsideredBadFitGaussianYCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredBadFitGaussianYCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitGaussianYCount_value, domain=ConsideredBadFitGaussianYCount, range=int)

slots.ConsideredBadFitGaussianXCount_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ConsideredBadFitGaussianXCount_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ConsideredBadFitGaussianXCount_value, domain=ConsideredBadFitGaussianXCount, range=int)

slots.AverageBeadFitAiryR2Z_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFitAiryR2Z_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFitAiryR2Z_value, domain=AverageBeadFitAiryR2Z, range=float)

slots.AverageBeadFitAiryR2Y_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFitAiryR2Y_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFitAiryR2Y_value, domain=AverageBeadFitAiryR2Y, range=float)

slots.AverageBeadFitAiryR2X_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFitAiryR2X_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFitAiryR2X_value, domain=AverageBeadFitAiryR2X, range=float)

slots.AverageBeadFitGaussianR2Z_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFitGaussianR2Z_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFitGaussianR2Z_value, domain=AverageBeadFitGaussianR2Z, range=float)

slots.AverageBeadFitGaussianR2Y_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFitGaussianR2Y_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFitGaussianR2Y_value, domain=AverageBeadFitGaussianR2Y, range=float)

slots.AverageBeadFitGaussianR2X_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFitGaussianR2X_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFitGaussianR2X_value, domain=AverageBeadFitGaussianR2X, range=float)

slots.AverageBeadFwhmPixelZ_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFwhmPixelZ_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmPixelZ_value, domain=AverageBeadFwhmPixelZ, range=float)

slots.AverageBeadFwhmPixelY_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFwhmPixelY_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmPixelY_value, domain=AverageBeadFwhmPixelY, range=float)

slots.AverageBeadFwhmPixelX_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFwhmPixelX_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmPixelX_value, domain=AverageBeadFwhmPixelX, range=float)

slots.AverageBeadFwhmMicronZ_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFwhmMicronZ_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmMicronZ_value, domain=AverageBeadFwhmMicronZ, range=float)

slots.AverageBeadFwhmMicronY_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFwhmMicronY_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmMicronY_value, domain=AverageBeadFwhmMicronY, range=float)

slots.AverageBeadFwhmMicronX_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFwhmMicronX_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmMicronX_value, domain=AverageBeadFwhmMicronX, range=float)

slots.AverageBeadFwhmLateralAsymmetryRatio_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFwhmLateralAsymmetryRatio_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmLateralAsymmetryRatio_value, domain=AverageBeadFwhmLateralAsymmetryRatio, range=float)

slots.AverageBeadFwhmAxialAsymmetryRatio_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadFwhmAxialAsymmetryRatio_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadFwhmAxialAsymmetryRatio_value, domain=AverageBeadFwhmAxialAsymmetryRatio, range=float)

slots.AverageBeadIntensityIntegrated_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadIntensityIntegrated_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadIntensityIntegrated_value, domain=AverageBeadIntensityIntegrated, range=float)

slots.AverageBeadIntensityMax_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadIntensityMax_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadIntensityMax_value, domain=AverageBeadIntensityMax, range=float)

slots.AverageBeadIntensityMin_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="AverageBeadIntensityMin_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.AverageBeadIntensityMin_value, domain=AverageBeadIntensityMin, range=float)

slots.CoRegistrationDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="CoRegistrationDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CoRegistrationDataset_input_data, domain=CoRegistrationDataset, range=Union[dict, CoRegistrationInputData])

slots.CoRegistrationDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="CoRegistrationDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CoRegistrationDataset_input_parameters, domain=CoRegistrationDataset, range=Optional[Union[dict, CoRegistrationInputParameters]])

slots.CoRegistrationDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="CoRegistrationDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CoRegistrationDataset_output, domain=CoRegistrationDataset, range=Optional[Union[dict, CoRegistrationOutput]])

slots.CoRegistrationDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="CoRegistrationDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CoRegistrationDataset_sample, domain=CoRegistrationDataset, range=Optional[Union[str, MultiWavelengthBeadsName]])

slots.LightSourcePowerDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="LightSourcePowerDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LightSourcePowerDataset_input_data, domain=LightSourcePowerDataset, range=Union[dict, LightSourcePowerInputData])

slots.LightSourcePowerDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="LightSourcePowerDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LightSourcePowerDataset_input_parameters, domain=LightSourcePowerDataset, range=Optional[Union[dict, LightSourcePowerInputParameters]])

slots.LightSourcePowerDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="LightSourcePowerDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LightSourcePowerDataset_output, domain=LightSourcePowerDataset, range=Optional[Union[dict, LightSourcePowerOutput]])

slots.NrOfMeasurements_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="NrOfMeasurements_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.NrOfMeasurements_value, domain=NrOfMeasurements, range=int)

slots.PowerLinearityStartDatetime_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="PowerLinearityStartDatetime_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PowerLinearityStartDatetime_value, domain=PowerLinearityStartDatetime, range=Union[str, XSDDateTime])

slots.PowerLinearityEndDatetime_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="PowerLinearityEndDatetime_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PowerLinearityEndDatetime_value, domain=PowerLinearityEndDatetime, range=Union[str, XSDDateTime])

slots.ShortTermPowerStabilityStartDatetime_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ShortTermPowerStabilityStartDatetime_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ShortTermPowerStabilityStartDatetime_value, domain=ShortTermPowerStabilityStartDatetime, range=Union[str, XSDDateTime])

slots.ShortTermPowerStabilityEndDatetime_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="ShortTermPowerStabilityEndDatetime_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ShortTermPowerStabilityEndDatetime_value, domain=ShortTermPowerStabilityEndDatetime, range=Union[str, XSDDateTime])

slots.LongTermPowerStabilityStartDatetime_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="LongTermPowerStabilityStartDatetime_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LongTermPowerStabilityStartDatetime_value, domain=LongTermPowerStabilityStartDatetime, range=Union[str, XSDDateTime])

slots.LongTermPowerStabilityEndDatetime_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="LongTermPowerStabilityEndDatetime_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LongTermPowerStabilityEndDatetime_value, domain=LongTermPowerStabilityEndDatetime, range=Union[str, XSDDateTime])

slots.StageDriftDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="StageDriftDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftDataset_input_data, domain=StageDriftDataset, range=Union[dict, StageDriftInputData])

slots.StageDriftDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="StageDriftDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftDataset_input_parameters, domain=StageDriftDataset, range=Optional[Union[dict, StageDriftInputParameters]])

slots.StageDriftDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="StageDriftDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftDataset_output, domain=StageDriftDataset, range=Optional[Union[dict, StageDriftOutput]])

slots.StageDriftDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="StageDriftDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftDataset_sample, domain=StageDriftDataset, range=Optional[Union[str, NonPSFBeadsName]])

slots.StageDriftInputParameters_channel_nr = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/channel_nr'], name="StageDriftInputParameters_channel_nr", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/channel_nr'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftInputParameters_channel_nr, domain=StageDriftInputParameters, range=Optional[int])

slots.StabilizationTimePointX_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="StabilizationTimePointX_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StabilizationTimePointX_value, domain=StabilizationTimePointX, range=int)

slots.StabilizationTimePointY_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="StabilizationTimePointY_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StabilizationTimePointY_value, domain=StabilizationTimePointY, range=int)

slots.StabilizationTimePointZ_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="StabilizationTimePointZ_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StabilizationTimePointZ_value, domain=StabilizationTimePointZ, range=int)

slots.StabilizationTimePoint3D_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="StabilizationTimePoint3D_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StabilizationTimePoint3D_value, domain=StabilizationTimePoint3D, range=int)

slots.UserExperimentDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="UserExperimentDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentDataset_input_data, domain=UserExperimentDataset, range=Union[dict, UserExperimentInputData])

slots.UserExperimentDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="UserExperimentDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentDataset_input_parameters, domain=UserExperimentDataset, range=Optional[Union[dict, UserExperimentInputParameters]])

slots.UserExperimentDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="UserExperimentDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentDataset_output, domain=UserExperimentDataset, range=Optional[Union[dict, UserExperimentOutput]])

slots.UserExperimentDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="UserExperimentDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentDataset_sample, domain=UserExperimentDataset, range=Optional[Union[str, UserExperimentName]])

slots.UserExperimentOutput_intensity_profiles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/intensity_profiles'], name="UserExperimentOutput_intensity_profiles", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/intensity_profiles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentOutput_intensity_profiles, domain=UserExperimentOutput, range=Optional[Union[dict[Union[str, TableName], Union[dict, "Table"]], list[Union[dict, "Table"]]]])

slots.SaturatedChannels_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="SaturatedChannels_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.SaturatedChannels_value, domain=SaturatedChannels, range=int)

slots.Mask_x_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/x_coord'], name="Mask_x_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/x_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.Mask_x_coord, domain=Mask, range=int)

slots.Mask_y_coord = Slot(uri=MICROSCOPEMETRICS_SCHEMA['limi/y_coord'], name="Mask_y_coord", curie=MICROSCOPEMETRICS_SCHEMA.curie('limi/y_coord'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.Mask_y_coord, domain=Mask, range=int)
