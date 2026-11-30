# Auto generated from microscopemetrics_schema.yaml by pythongen.py version: 0.0.1
# Generation date: 2026-09-16T09:37:21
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



MetaObject = Any

@dataclass(repr=False)
class NamedObject(YAMLRoot):
    """
    An object with a name and a description
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/NamedObject"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/NamedObject"
    class_name: ClassVar[str] = "NamedObject"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.NamedObject

    name: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataReference(YAMLRoot):
    """
    A reference to a data resource
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/DataReference"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/DataReference"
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
class MetricsObject(NamedObject):
    """
    A base object for all microscope-metrics objects.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/MetricsObject"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/MetricsObject"
    class_name: ClassVar[str] = "MetricsObject"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MetricsObject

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

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/MicroscopeCollection"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/MicroscopeCollection"
    class_name: ClassVar[str] = "MicroscopeCollection"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MicroscopeCollection

    microscope_collection: Union[Union[dict, "Microscope"], list[Union[dict, "Microscope"]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.microscope_collection):
            self.MissingRequiredField("microscope_collection")
        if not isinstance(self.microscope_collection, list):
            self.microscope_collection = [self.microscope_collection] if self.microscope_collection is not None else []
        self.microscope_collection = [v if isinstance(v, Microscope) else Microscope(**as_dict(v)) for v in self.microscope_collection]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Microscope(MetricsObject):
    """
    A microscope
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Microscope"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Microscope"
    class_name: ClassVar[str] = "Microscope"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Microscope

    microscope_type: Optional[Union[str, "MicroscopeTypeEnum"]] = None
    manufacturer: Optional[str] = None
    model: Optional[str] = None
    serial_number: Optional[str] = None
    comment_collection: Optional[Union[Union[dict, "Comment"], list[Union[dict, "Comment"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.microscope_type is not None and not isinstance(self.microscope_type, MicroscopeTypeEnum):
            self.microscope_type = MicroscopeTypeEnum(self.microscope_type)

        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        if self.model is not None and not isinstance(self.model, str):
            self.model = str(self.model)

        if self.serial_number is not None and not isinstance(self.serial_number, str):
            self.serial_number = str(self.serial_number)

        self._normalize_inlined_as_list(slot_name="comment_collection", slot_type=Comment, key_name="comment_datetime", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Sample(NamedObject):
    """
    A sample is a standard physical object that is imaged by a microscope
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Sample"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Sample"
    class_name: ClassVar[str] = "Sample"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Sample

    preparation_protocol: Union[dict, "Protocol"] = None
    preparation_datetime: Optional[Union[str, XSDDateTime]] = None
    manufacturer: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.preparation_protocol):
            self.MissingRequiredField("preparation_protocol")
        if not isinstance(self.preparation_protocol, Protocol):
            self.preparation_protocol = Protocol(**as_dict(self.preparation_protocol))

        if self.preparation_datetime is not None and not isinstance(self.preparation_datetime, XSDDateTime):
            self.preparation_datetime = XSDDateTime(self.preparation_datetime)

        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Protocol(NamedObject):
    """
    Set of instructions for preparing a sample or acquiring data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Protocol"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Protocol"
    class_name: ClassVar[str] = "Protocol"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Protocol

    version: str = None
    url: str = None
    authors: Optional[Union[Union[dict, "Experimenter"], list[Union[dict, "Experimenter"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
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
        self.authors = [v if isinstance(v, Experimenter) else Experimenter(**as_dict(v)) for v in self.authors]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Experimenter(MetricsObject):
    """
    The person that performed the experiment or developed the protocol
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Experimenter"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Experimenter"
    class_name: ClassVar[str] = "Experimenter"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Experimenter

    orcid: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.orcid is not None and not isinstance(self.orcid, str):
            self.orcid = str(self.orcid)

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

    comment_datetime: Union[str, XSDDateTime] = None
    comment_type: Union[str, "CommentTypesEnum"] = None
    text: str = None
    author: Optional[Union[dict, Experimenter]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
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

        if self.author is not None and not isinstance(self.author, Experimenter):
            self.author = Experimenter(**as_dict(self.author))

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

    dataset_collection: Optional[Union[Union[dict, "MetricsDataset"], list[Union[dict, "MetricsDataset"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="dataset_collection", slot_type=MetricsDataset, key_name="processed", keyed=False)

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

    dataset_class: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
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

    input_data: Union[dict, "MetricsInputData"] = None
    microscope: Union[dict, Microscope] = None
    processed: Union[bool, Bool] = False
    acquisition_datetime: Optional[Union[str, XSDDateTime]] = None
    output: Optional[Union[dict, "MetricsOutput"]] = None
    experimenter: Optional[Union[dict, Experimenter]] = None
    acquisition_protocol: Optional[Union[dict, Protocol]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, MetricsInputData):
            self.input_data = MetricsInputData()

        if self._is_empty(self.microscope):
            self.MissingRequiredField("microscope")
        if not isinstance(self.microscope, Microscope):
            self.microscope = Microscope(**as_dict(self.microscope))

        if self._is_empty(self.processed):
            self.MissingRequiredField("processed")
        if not isinstance(self.processed, Bool):
            self.processed = Bool(self.processed)

        if self.acquisition_datetime is not None and not isinstance(self.acquisition_datetime, XSDDateTime):
            self.acquisition_datetime = XSDDateTime(self.acquisition_datetime)

        if self.output is not None and not isinstance(self.output, MetricsOutput):
            self.output = MetricsOutput(**as_dict(self.output))

        if self.experimenter is not None and not isinstance(self.experimenter, Experimenter):
            self.experimenter = Experimenter(**as_dict(self.experimenter))

        if self.acquisition_protocol is not None and not isinstance(self.acquisition_protocol, Protocol):
            self.acquisition_protocol = Protocol(**as_dict(self.acquisition_protocol))

        super().__post_init__(**kwargs)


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

    sample: Optional[Union[dict, Sample]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.sample is not None and not isinstance(self.sample, Sample):
            self.sample = Sample(**as_dict(self.sample))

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

    input_parameters: Optional[Union[dict, "MetricsInputParameters"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.input_parameters is not None and not isinstance(self.input_parameters, MetricsInputParameters):
            self.input_parameters = MetricsInputParameters()

        super().__post_init__(**kwargs)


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

    key_measurements: Union[Union[dict, "MeasurementsSeries"], list[Union[dict, "MeasurementsSeries"]]] = None
    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    validated: Union[bool, Bool] = False
    comment: Optional[Union[dict, Comment]] = None
    processing_entity: Optional[Union[str, list[str]]] = empty_list()
    processing_log: Optional[str] = None
    warnings: Optional[Union[str, list[str]]] = empty_list()
    errors: Optional[Union[str, list[str]]] = empty_list()
    validation_datetime: Optional[Union[str, XSDDateTime]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.key_measurements):
            self.MissingRequiredField("key_measurements")
        if not isinstance(self.key_measurements, list):
            self.key_measurements = [self.key_measurements] if self.key_measurements is not None else []
        self.key_measurements = [v if isinstance(v, MeasurementsSeries) else MeasurementsSeries(**as_dict(v)) for v in self.key_measurements]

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

        if self.comment is not None and not isinstance(self.comment, Comment):
            self.comment = Comment(**as_dict(self.comment))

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

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Image(MetricsObject):
    """
    A microscope-metrics image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Image"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Image"
    class_name: ClassVar[str] = "Image"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Image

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

    def __post_init__(self, *_: str, **kwargs: Any):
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

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ImageMask(Image):
    """
    A mask image. Either a binary image or a label image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/ImageMask"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/ImageMask"
    class_name: ClassVar[str] = "ImageMask"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ImageMask

    shape_x: int = None
    shape_y: int = None
    shape_z: int = 1
    shape_c: int = 1
    shape_t: int = 1

@dataclass(repr=False)
class OrthogonalImage(Image):
    """
    An image that is orthogonal to the main image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/OrthogonalImage"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/OrthogonalImage"
    class_name: ClassVar[str] = "OrthogonalImage"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.OrthogonalImage

    shape_x: int = None
    shape_y: int = None
    source_roi: Union[dict, "Roi"] = None
    axis: Union[str, "PlaneAxisEnum"] = None
    shape_z: int = 1
    shape_c: int = 1
    shape_t: int = 1

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.source_roi):
            self.MissingRequiredField("source_roi")
        if not isinstance(self.source_roi, Roi):
            self.source_roi = Roi(**as_dict(self.source_roi))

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

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/ChannelSeries"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/ChannelSeries"
    class_name: ClassVar[str] = "ChannelSeries"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.ChannelSeries

    channels: Union[Union[dict, "Channel"], list[Union[dict, "Channel"]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.channels):
            self.MissingRequiredField("channels")
        if not isinstance(self.channels, list):
            self.channels = [self.channels] if self.channels is not None else []
        self.channels = [v if isinstance(v, Channel) else Channel(**as_dict(v)) for v in self.channels]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Channel(MetricsObject):
    """
    A image channel
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Channel"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Channel"
    class_name: ClassVar[str] = "Channel"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Channel

    excitation_wavelength_nm: Optional[float] = None
    emission_wavelength_nm: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.excitation_wavelength_nm is not None and not isinstance(self.excitation_wavelength_nm, float):
            self.excitation_wavelength_nm = float(self.excitation_wavelength_nm)

        if self.emission_wavelength_nm is not None and not isinstance(self.emission_wavelength_nm, float):
            self.emission_wavelength_nm = float(self.emission_wavelength_nm)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TimeSeries(YAMLRoot):
    """
    A series whose values represent time
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/TimeSeries"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/TimeSeries"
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

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Column"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Column"
    class_name: ClassVar[str] = "Column"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Column

    data_type: str = "str"
    source_reference: Optional[Union[dict, DataReference]] = None
    values: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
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
class Roi(MetricsObject):
    """
    A ROI (Region Of Interest). Collection of shapes and an image to which they are applied
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Roi"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Roi"
    class_name: ClassVar[str] = "Roi"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Roi

    points: Optional[Union[Union[dict, "Point"], list[Union[dict, "Point"]]]] = empty_list()
    lines: Optional[Union[Union[dict, "Line"], list[Union[dict, "Line"]]]] = empty_list()
    rectangles: Optional[Union[Union[dict, "Rectangle"], list[Union[dict, "Rectangle"]]]] = empty_list()
    ellipses: Optional[Union[Union[dict, "Ellipse"], list[Union[dict, "Ellipse"]]]] = empty_list()
    polygons: Optional[Union[Union[dict, "Polygon"], list[Union[dict, "Polygon"]]]] = empty_list()
    masks: Optional[Union[Union[dict, "Mask"], list[Union[dict, "Mask"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="points", slot_type=Point, key_name="x", keyed=False)

        self._normalize_inlined_as_list(slot_name="lines", slot_type=Line, key_name="x1", keyed=False)

        self._normalize_inlined_as_list(slot_name="rectangles", slot_type=Rectangle, key_name="x", keyed=False)

        self._normalize_inlined_as_list(slot_name="ellipses", slot_type=Ellipse, key_name="x", keyed=False)

        self._normalize_inlined_as_list(slot_name="polygons", slot_type=Polygon, key_name="is_open", keyed=False)

        self._normalize_inlined_as_list(slot_name="masks", slot_type=Mask, key_name="x", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Shape(NamedObject):
    """
    A shape
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Shape"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Shape"
    class_name: ClassVar[str] = "Shape"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Shape

    z: Optional[float] = None
    c: Optional[int] = None
    t: Optional[int] = None
    fill_color: Optional[Union[dict, "Color"]] = None
    stroke_color: Optional[Union[dict, "Color"]] = None
    stroke_width: Optional[int] = 1

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.z is not None and not isinstance(self.z, float):
            self.z = float(self.z)

        if self.c is not None and not isinstance(self.c, int):
            self.c = int(self.c)

        if self.t is not None and not isinstance(self.t, int):
            self.t = int(self.t)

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

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Point"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Point"
    class_name: ClassVar[str] = "Point"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Point

    x: float = None
    y: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.x):
            self.MissingRequiredField("x")
        if not isinstance(self.x, float):
            self.x = float(self.x)

        if self._is_empty(self.y):
            self.MissingRequiredField("y")
        if not isinstance(self.y, float):
            self.y = float(self.y)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Line(Shape):
    """
    A line as defined by x1, y1, x2, y2 coordinates
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Line"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Line"
    class_name: ClassVar[str] = "Line"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Line

    x1: float = None
    y1: float = None
    x2: float = None
    y2: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.x1):
            self.MissingRequiredField("x1")
        if not isinstance(self.x1, float):
            self.x1 = float(self.x1)

        if self._is_empty(self.y1):
            self.MissingRequiredField("y1")
        if not isinstance(self.y1, float):
            self.y1 = float(self.y1)

        if self._is_empty(self.x2):
            self.MissingRequiredField("x2")
        if not isinstance(self.x2, float):
            self.x2 = float(self.x2)

        if self._is_empty(self.y2):
            self.MissingRequiredField("y2")
        if not isinstance(self.y2, float):
            self.y2 = float(self.y2)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Rectangle(Shape):
    """
    A rectangle as defined by x, y coordinates and width, height
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Rectangle"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Rectangle"
    class_name: ClassVar[str] = "Rectangle"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Rectangle

    x: float = None
    y: float = None
    w: float = None
    h: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.x):
            self.MissingRequiredField("x")
        if not isinstance(self.x, float):
            self.x = float(self.x)

        if self._is_empty(self.y):
            self.MissingRequiredField("y")
        if not isinstance(self.y, float):
            self.y = float(self.y)

        if self._is_empty(self.w):
            self.MissingRequiredField("w")
        if not isinstance(self.w, float):
            self.w = float(self.w)

        if self._is_empty(self.h):
            self.MissingRequiredField("h")
        if not isinstance(self.h, float):
            self.h = float(self.h)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Ellipse(Shape):
    """
    An ellipse as defined by x, y coordinates and x and y radii
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Ellipse"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Ellipse"
    class_name: ClassVar[str] = "Ellipse"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Ellipse

    x: float = None
    y: float = None
    w: float = None
    h: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.x):
            self.MissingRequiredField("x")
        if not isinstance(self.x, float):
            self.x = float(self.x)

        if self._is_empty(self.y):
            self.MissingRequiredField("y")
        if not isinstance(self.y, float):
            self.y = float(self.y)

        if self._is_empty(self.w):
            self.MissingRequiredField("w")
        if not isinstance(self.w, float):
            self.w = float(self.w)

        if self._is_empty(self.h):
            self.MissingRequiredField("h")
        if not isinstance(self.h, float):
            self.h = float(self.h)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Polygon(Shape):
    """
    A polygon as defined by a series of vertexes and a boolean to indicate if closed or not
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Polygon"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Polygon"
    class_name: ClassVar[str] = "Polygon"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Polygon

    vertexes: Union[Union[dict, "Vertex"], list[Union[dict, "Vertex"]]] = None
    is_open: Union[bool, Bool] = False

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.vertexes):
            self.MissingRequiredField("vertexes")
        self._normalize_inlined_as_list(slot_name="vertexes", slot_type=Vertex, key_name="x", keyed=False)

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

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Vertex"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Vertex"
    class_name: ClassVar[str] = "Vertex"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Vertex

    x: float = None
    y: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.x):
            self.MissingRequiredField("x")
        if not isinstance(self.x, float):
            self.x = float(self.x)

        if self._is_empty(self.y):
            self.MissingRequiredField("y")
        if not isinstance(self.y, float):
            self.y = float(self.y)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Mask(Shape):
    """
    A mask as defined by a boolean image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Mask"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Mask"
    class_name: ClassVar[str] = "Mask"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Mask

    x: float = None
    y: float = None
    mask: Optional[Union[dict, ImageMask]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.x):
            self.MissingRequiredField("x")
        if not isinstance(self.x, float):
            self.x = float(self.x)

        if self._is_empty(self.y):
            self.MissingRequiredField("y")
        if not isinstance(self.y, float):
            self.y = float(self.y)

        if self.mask is not None and not isinstance(self.mask, ImageMask):
            self.mask = ImageMask(**as_dict(self.mask))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Color(YAMLRoot):
    """
    A color as defined by RGB values and an optional alpha value
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["core/Color"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:core/Color"
    class_name: ClassVar[str] = "Color"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.Color

    r: int = 128
    g: int = 128
    b: int = 128
    alpha: Optional[int] = 255

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.r):
            self.MissingRequiredField("r")
        if not isinstance(self.r, int):
            self.r = int(self.r)

        if self._is_empty(self.g):
            self.MissingRequiredField("g")
        if not isinstance(self.g, int):
            self.g = int(self.g)

        if self._is_empty(self.b):
            self.MissingRequiredField("b")
        if not isinstance(self.b, int):
            self.b = int(self.b)

        if self.alpha is not None and not isinstance(self.alpha, int):
            self.alpha = int(self.alpha)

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

    intensity_profiles_table: Optional[Union[dict, "Table"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.intensity_profiles_table is not None and not isinstance(self.intensity_profiles_table, Table):
            self.intensity_profiles_table = Table(**as_dict(self.intensity_profiles_table))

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

    measurements_table: Optional[Union[dict, "Table"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.measurements_table is not None and not isinstance(self.measurements_table, Table):
            self.measurements_table = Table(**as_dict(self.measurements_table))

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

    columns: Union[Union[dict, Column], list[Union[dict, Column]]] = None
    table_data: Optional[Union[dict, MetaObject]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.columns):
            self.MissingRequiredField("columns")
        self._normalize_inlined_as_list(slot_name="columns", slot_type=Column, key_name="data_type", keyed=False)

        super().__post_init__(**kwargs)


class MeasurementsSeries(YAMLRoot):
    """
    A series of Measurements sharing the same conditional origin
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/MeasurementsSeries"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/MeasurementsSeries"
    class_name: ClassVar[str] = "MeasurementsSeries"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MeasurementsSeries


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
    aggregation_method: Optional[Union[str, "AggregationMethod"]] = None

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

        if self.aggregation_method is not None and not isinstance(self.aggregation_method, AggregationMethod):
            self.aggregation_method = AggregationMethod(self.aggregation_method)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HasImage(YAMLRoot):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/HasChannel"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/HasChannel"
    class_name: ClassVar[str] = "HasChannel"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasChannel

    channel_name: Optional[str] = None
    channel_nr: Optional[int] = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.channel_name is not None and not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self.channel_nr is not None and not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HasMeasurementDevice(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/HasMeasurementDevice"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/HasMeasurementDevice"
    class_name: ClassVar[str] = "HasMeasurementDevice"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasMeasurementDevice

    measurement_device: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.measurement_device):
            self.MissingRequiredField("measurement_device")
        if not isinstance(self.measurement_device, str):
            self.measurement_device = str(self.measurement_device)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HasMeasuredDevice(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["measurements/HasMeasuredDevice"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:measurements/HasMeasuredDevice"
    class_name: ClassVar[str] = "HasMeasuredDevice"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.HasMeasuredDevice

    measured_device: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.measured_device):
            self.MissingRequiredField("measured_device")
        if not isinstance(self.measured_device, str):
            self.measured_device = str(self.measured_device)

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

    microscope: Union[dict, Microscope] = None
    input_data: Union[dict, "FieldIlluminationInputData"] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, "FieldIlluminationInputParameters"]] = None
    output: Optional[Union[dict, "FieldIlluminationOutput"]] = None
    sample: Optional[Union[dict, "HomogeneousField"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, FieldIlluminationInputData):
            self.input_data = FieldIlluminationInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, FieldIlluminationInputParameters):
            self.input_parameters = FieldIlluminationInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, FieldIlluminationOutput):
            self.output = FieldIlluminationOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, HomogeneousField):
            self.sample = HomogeneousField(**as_dict(self.sample))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FieldIlluminationInputData(MetricsInputData):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/FieldIlluminationInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/FieldIlluminationInputData"
    class_name: ClassVar[str] = "FieldIlluminationInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FieldIlluminationInputData

    field_illumination_images: Union[Union[dict, Image], list[Union[dict, Image]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.field_illumination_images):
            self.MissingRequiredField("field_illumination_images")
        self._normalize_inlined_as_list(slot_name="field_illumination_images", slot_type=Image, key_name="shape_x", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FieldIlluminationInputParameters(MetricsInputParameters):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/FieldIlluminationOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/FieldIlluminationOutput"
    class_name: ClassVar[str] = "FieldIlluminationOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FieldIlluminationOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    key_measurements: Union[Union[dict, "FieldIlluminationKeyMeasurement"], list[Union[dict, "FieldIlluminationKeyMeasurement"]]] = None
    validated: Union[bool, Bool] = False
    intensity_profiles: Optional[Union[Union[dict, Table], list[Union[dict, Table]]]] = empty_list()
    roi_profiles: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    roi_corners: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    roi_centers_of_mass: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    roi_centers_geometric: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    roi_centers_fitted: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    roi_centers_max_intensity: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    roi_center_region: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.key_measurements):
            self.MissingRequiredField("key_measurements")
        if not isinstance(self.key_measurements, list):
            self.key_measurements = [self.key_measurements] if self.key_measurements is not None else []
        self.key_measurements = [v if isinstance(v, FieldIlluminationKeyMeasurement) else FieldIlluminationKeyMeasurement(**as_dict(v)) for v in self.key_measurements]

        if not isinstance(self.intensity_profiles, list):
            self.intensity_profiles = [self.intensity_profiles] if self.intensity_profiles is not None else []
        self.intensity_profiles = [v if isinstance(v, Table) else Table(**as_dict(v)) for v in self.intensity_profiles]

        if not isinstance(self.roi_profiles, list):
            self.roi_profiles = [self.roi_profiles] if self.roi_profiles is not None else []
        self.roi_profiles = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.roi_profiles]

        if not isinstance(self.roi_corners, list):
            self.roi_corners = [self.roi_corners] if self.roi_corners is not None else []
        self.roi_corners = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.roi_corners]

        if not isinstance(self.roi_centers_of_mass, list):
            self.roi_centers_of_mass = [self.roi_centers_of_mass] if self.roi_centers_of_mass is not None else []
        self.roi_centers_of_mass = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.roi_centers_of_mass]

        if not isinstance(self.roi_centers_geometric, list):
            self.roi_centers_geometric = [self.roi_centers_geometric] if self.roi_centers_geometric is not None else []
        self.roi_centers_geometric = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.roi_centers_geometric]

        if not isinstance(self.roi_centers_fitted, list):
            self.roi_centers_fitted = [self.roi_centers_fitted] if self.roi_centers_fitted is not None else []
        self.roi_centers_fitted = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.roi_centers_fitted]

        if not isinstance(self.roi_centers_max_intensity, list):
            self.roi_centers_max_intensity = [self.roi_centers_max_intensity] if self.roi_centers_max_intensity is not None else []
        self.roi_centers_max_intensity = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.roi_centers_max_intensity]

        if not isinstance(self.roi_center_region, list):
            self.roi_center_region = [self.roi_center_region] if self.roi_center_region is not None else []
        self.roi_center_region = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.roi_center_region]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FieldIlluminationKeyMeasurement(MeasurementsSeries):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/FieldIlluminationKeyMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/FieldIlluminationKeyMeasurement"
    class_name: ClassVar[str] = "FieldIlluminationKeyMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.FieldIlluminationKeyMeasurement

    center_region_intensity_fraction: Optional[Union[dict, "CenterRegionIntensityFraction"]] = None
    center_region_area_fraction: Optional[Union[dict, "CenterRegionAreaFraction"]] = None
    center_of_mass_y: Optional[Union[dict, "CenterOfMassY"]] = None
    center_of_mass_y_relative: Optional[Union[dict, "CenterOfMassYRelative"]] = None
    center_of_mass_x: Optional[Union[dict, "CenterOfMassX"]] = None
    center_of_mass_x_relative: Optional[Union[dict, "CenterOfMassXRelative"]] = None
    center_of_mass_distance_relative: Optional[Union[dict, "CenterOfMassDistanceRelative"]] = None
    center_geometric_y: Optional[Union[dict, "CenterGeometricY"]] = None
    center_geometric_y_relative: Optional[Union[dict, "CenterGeometricYRelative"]] = None
    center_geometric_x: Optional[Union[dict, "CenterGeometricX"]] = None
    center_geometric_x_relative: Optional[Union[dict, "CenterGeometricXRelative"]] = None
    center_geometric_distance_relative: Optional[Union[dict, "CenterGeometricDistanceRelative"]] = None
    center_fitted_y: Optional[Union[dict, "CenterFittedY"]] = None
    center_fitted_y_relative: Optional[Union[dict, "CenterFittedYRelative"]] = None
    center_fitted_x: Optional[Union[dict, "CenterFittedX"]] = None
    center_fitted_x_relative: Optional[Union[dict, "CenterFittedXRelative"]] = None
    center_fitted_distance_relative: Optional[Union[dict, "CenterFittedDistanceRelative"]] = None
    max_intensity: Optional[Union[dict, "MaxIntensity"]] = None
    max_min_intensity_ratio: Optional[Union[dict, "MaxMinIntensityRatio"]] = None
    mean_corner_intensity_ratio: Optional[Union[dict, "MeanCornerIntensityRatio"]] = None
    min_corner_intensity_ratio: Optional[Union[dict, "MinCornerIntensityRatio"]] = None
    max_intensity_pos_y: Optional[Union[dict, "MaxIntensityPosY"]] = None
    max_intensity_pos_y_relative: Optional[Union[dict, "MaxIntensityPosYRelative"]] = None
    max_intensity_pos_x: Optional[Union[dict, "MaxIntensityPosX"]] = None
    max_intensity_pos_x_relative: Optional[Union[dict, "MaxIntensityPosXRelative"]] = None
    max_intensity_distance_relative: Optional[Union[dict, "MaxIntensityDistanceRelative"]] = None
    top_left_intensity_mean: Optional[Union[dict, "TopLeftIntensityMean"]] = None
    top_left_intensity_ratio: Optional[Union[dict, "TopLeftIntensityRatio"]] = None
    top_center_intensity_mean: Optional[Union[dict, "TopCenterIntensityMean"]] = None
    top_center_intensity_ratio: Optional[Union[dict, "TopCenterIntensityRatio"]] = None
    top_right_intensity_mean: Optional[Union[dict, "TopRightIntensityMean"]] = None
    top_right_intensity_ratio: Optional[Union[dict, "TopRightIntensityRatio"]] = None
    middle_left_intensity_mean: Optional[Union[dict, "MiddleLeftIntensityMean"]] = None
    middle_left_intensity_ratio: Optional[Union[dict, "MiddleLeftIntensityRatio"]] = None
    middle_center_intensity_mean: Optional[Union[dict, "MiddleCenterIntensityMean"]] = None
    middle_center_intensity_ratio: Optional[Union[dict, "MiddleCenterIntensityRatio"]] = None
    middle_right_intensity_mean: Optional[Union[dict, "MiddleRightIntensityMean"]] = None
    middle_right_intensity_ratio: Optional[Union[dict, "MiddleRightIntensityRatio"]] = None
    bottom_left_intensity_mean: Optional[Union[dict, "BottomLeftIntensityMean"]] = None
    bottom_left_intensity_ratio: Optional[Union[dict, "BottomLeftIntensityRatio"]] = None
    bottom_center_intensity_mean: Optional[Union[dict, "BottomCenterIntensityMean"]] = None
    bottom_center_intensity_ratio: Optional[Union[dict, "BottomCenterIntensityRatio"]] = None
    bottom_right_intensity_mean: Optional[Union[dict, "BottomRightIntensityMean"]] = None
    bottom_right_intensity_ratio: Optional[Union[dict, "BottomRightIntensityRatio"]] = None
    image_name: Optional[str] = None
    image_id: Optional[str] = None
    channel_name: Optional[str] = None
    channel_nr: Optional[int] = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.center_region_intensity_fraction is not None and not isinstance(self.center_region_intensity_fraction, CenterRegionIntensityFraction):
            self.center_region_intensity_fraction = CenterRegionIntensityFraction(**as_dict(self.center_region_intensity_fraction))

        if self.center_region_area_fraction is not None and not isinstance(self.center_region_area_fraction, CenterRegionAreaFraction):
            self.center_region_area_fraction = CenterRegionAreaFraction(**as_dict(self.center_region_area_fraction))

        if self.center_of_mass_y is not None and not isinstance(self.center_of_mass_y, CenterOfMassY):
            self.center_of_mass_y = CenterOfMassY(**as_dict(self.center_of_mass_y))

        if self.center_of_mass_y_relative is not None and not isinstance(self.center_of_mass_y_relative, CenterOfMassYRelative):
            self.center_of_mass_y_relative = CenterOfMassYRelative(**as_dict(self.center_of_mass_y_relative))

        if self.center_of_mass_x is not None and not isinstance(self.center_of_mass_x, CenterOfMassX):
            self.center_of_mass_x = CenterOfMassX(**as_dict(self.center_of_mass_x))

        if self.center_of_mass_x_relative is not None and not isinstance(self.center_of_mass_x_relative, CenterOfMassXRelative):
            self.center_of_mass_x_relative = CenterOfMassXRelative(**as_dict(self.center_of_mass_x_relative))

        if self.center_of_mass_distance_relative is not None and not isinstance(self.center_of_mass_distance_relative, CenterOfMassDistanceRelative):
            self.center_of_mass_distance_relative = CenterOfMassDistanceRelative(**as_dict(self.center_of_mass_distance_relative))

        if self.center_geometric_y is not None and not isinstance(self.center_geometric_y, CenterGeometricY):
            self.center_geometric_y = CenterGeometricY(**as_dict(self.center_geometric_y))

        if self.center_geometric_y_relative is not None and not isinstance(self.center_geometric_y_relative, CenterGeometricYRelative):
            self.center_geometric_y_relative = CenterGeometricYRelative(**as_dict(self.center_geometric_y_relative))

        if self.center_geometric_x is not None and not isinstance(self.center_geometric_x, CenterGeometricX):
            self.center_geometric_x = CenterGeometricX(**as_dict(self.center_geometric_x))

        if self.center_geometric_x_relative is not None and not isinstance(self.center_geometric_x_relative, CenterGeometricXRelative):
            self.center_geometric_x_relative = CenterGeometricXRelative(**as_dict(self.center_geometric_x_relative))

        if self.center_geometric_distance_relative is not None and not isinstance(self.center_geometric_distance_relative, CenterGeometricDistanceRelative):
            self.center_geometric_distance_relative = CenterGeometricDistanceRelative(**as_dict(self.center_geometric_distance_relative))

        if self.center_fitted_y is not None and not isinstance(self.center_fitted_y, CenterFittedY):
            self.center_fitted_y = CenterFittedY(**as_dict(self.center_fitted_y))

        if self.center_fitted_y_relative is not None and not isinstance(self.center_fitted_y_relative, CenterFittedYRelative):
            self.center_fitted_y_relative = CenterFittedYRelative(**as_dict(self.center_fitted_y_relative))

        if self.center_fitted_x is not None and not isinstance(self.center_fitted_x, CenterFittedX):
            self.center_fitted_x = CenterFittedX(**as_dict(self.center_fitted_x))

        if self.center_fitted_x_relative is not None and not isinstance(self.center_fitted_x_relative, CenterFittedXRelative):
            self.center_fitted_x_relative = CenterFittedXRelative(**as_dict(self.center_fitted_x_relative))

        if self.center_fitted_distance_relative is not None and not isinstance(self.center_fitted_distance_relative, CenterFittedDistanceRelative):
            self.center_fitted_distance_relative = CenterFittedDistanceRelative(**as_dict(self.center_fitted_distance_relative))

        if self.max_intensity is not None and not isinstance(self.max_intensity, MaxIntensity):
            self.max_intensity = MaxIntensity(**as_dict(self.max_intensity))

        if self.max_min_intensity_ratio is not None and not isinstance(self.max_min_intensity_ratio, MaxMinIntensityRatio):
            self.max_min_intensity_ratio = MaxMinIntensityRatio(**as_dict(self.max_min_intensity_ratio))

        if self.mean_corner_intensity_ratio is not None and not isinstance(self.mean_corner_intensity_ratio, MeanCornerIntensityRatio):
            self.mean_corner_intensity_ratio = MeanCornerIntensityRatio(**as_dict(self.mean_corner_intensity_ratio))

        if self.min_corner_intensity_ratio is not None and not isinstance(self.min_corner_intensity_ratio, MinCornerIntensityRatio):
            self.min_corner_intensity_ratio = MinCornerIntensityRatio(**as_dict(self.min_corner_intensity_ratio))

        if self.max_intensity_pos_y is not None and not isinstance(self.max_intensity_pos_y, MaxIntensityPosY):
            self.max_intensity_pos_y = MaxIntensityPosY(**as_dict(self.max_intensity_pos_y))

        if self.max_intensity_pos_y_relative is not None and not isinstance(self.max_intensity_pos_y_relative, MaxIntensityPosYRelative):
            self.max_intensity_pos_y_relative = MaxIntensityPosYRelative(**as_dict(self.max_intensity_pos_y_relative))

        if self.max_intensity_pos_x is not None and not isinstance(self.max_intensity_pos_x, MaxIntensityPosX):
            self.max_intensity_pos_x = MaxIntensityPosX(**as_dict(self.max_intensity_pos_x))

        if self.max_intensity_pos_x_relative is not None and not isinstance(self.max_intensity_pos_x_relative, MaxIntensityPosXRelative):
            self.max_intensity_pos_x_relative = MaxIntensityPosXRelative(**as_dict(self.max_intensity_pos_x_relative))

        if self.max_intensity_distance_relative is not None and not isinstance(self.max_intensity_distance_relative, MaxIntensityDistanceRelative):
            self.max_intensity_distance_relative = MaxIntensityDistanceRelative(**as_dict(self.max_intensity_distance_relative))

        if self.top_left_intensity_mean is not None and not isinstance(self.top_left_intensity_mean, TopLeftIntensityMean):
            self.top_left_intensity_mean = TopLeftIntensityMean(**as_dict(self.top_left_intensity_mean))

        if self.top_left_intensity_ratio is not None and not isinstance(self.top_left_intensity_ratio, TopLeftIntensityRatio):
            self.top_left_intensity_ratio = TopLeftIntensityRatio(**as_dict(self.top_left_intensity_ratio))

        if self.top_center_intensity_mean is not None and not isinstance(self.top_center_intensity_mean, TopCenterIntensityMean):
            self.top_center_intensity_mean = TopCenterIntensityMean(**as_dict(self.top_center_intensity_mean))

        if self.top_center_intensity_ratio is not None and not isinstance(self.top_center_intensity_ratio, TopCenterIntensityRatio):
            self.top_center_intensity_ratio = TopCenterIntensityRatio(**as_dict(self.top_center_intensity_ratio))

        if self.top_right_intensity_mean is not None and not isinstance(self.top_right_intensity_mean, TopRightIntensityMean):
            self.top_right_intensity_mean = TopRightIntensityMean(**as_dict(self.top_right_intensity_mean))

        if self.top_right_intensity_ratio is not None and not isinstance(self.top_right_intensity_ratio, TopRightIntensityRatio):
            self.top_right_intensity_ratio = TopRightIntensityRatio(**as_dict(self.top_right_intensity_ratio))

        if self.middle_left_intensity_mean is not None and not isinstance(self.middle_left_intensity_mean, MiddleLeftIntensityMean):
            self.middle_left_intensity_mean = MiddleLeftIntensityMean(**as_dict(self.middle_left_intensity_mean))

        if self.middle_left_intensity_ratio is not None and not isinstance(self.middle_left_intensity_ratio, MiddleLeftIntensityRatio):
            self.middle_left_intensity_ratio = MiddleLeftIntensityRatio(**as_dict(self.middle_left_intensity_ratio))

        if self.middle_center_intensity_mean is not None and not isinstance(self.middle_center_intensity_mean, MiddleCenterIntensityMean):
            self.middle_center_intensity_mean = MiddleCenterIntensityMean(**as_dict(self.middle_center_intensity_mean))

        if self.middle_center_intensity_ratio is not None and not isinstance(self.middle_center_intensity_ratio, MiddleCenterIntensityRatio):
            self.middle_center_intensity_ratio = MiddleCenterIntensityRatio(**as_dict(self.middle_center_intensity_ratio))

        if self.middle_right_intensity_mean is not None and not isinstance(self.middle_right_intensity_mean, MiddleRightIntensityMean):
            self.middle_right_intensity_mean = MiddleRightIntensityMean(**as_dict(self.middle_right_intensity_mean))

        if self.middle_right_intensity_ratio is not None and not isinstance(self.middle_right_intensity_ratio, MiddleRightIntensityRatio):
            self.middle_right_intensity_ratio = MiddleRightIntensityRatio(**as_dict(self.middle_right_intensity_ratio))

        if self.bottom_left_intensity_mean is not None and not isinstance(self.bottom_left_intensity_mean, BottomLeftIntensityMean):
            self.bottom_left_intensity_mean = BottomLeftIntensityMean(**as_dict(self.bottom_left_intensity_mean))

        if self.bottom_left_intensity_ratio is not None and not isinstance(self.bottom_left_intensity_ratio, BottomLeftIntensityRatio):
            self.bottom_left_intensity_ratio = BottomLeftIntensityRatio(**as_dict(self.bottom_left_intensity_ratio))

        if self.bottom_center_intensity_mean is not None and not isinstance(self.bottom_center_intensity_mean, BottomCenterIntensityMean):
            self.bottom_center_intensity_mean = BottomCenterIntensityMean(**as_dict(self.bottom_center_intensity_mean))

        if self.bottom_center_intensity_ratio is not None and not isinstance(self.bottom_center_intensity_ratio, BottomCenterIntensityRatio):
            self.bottom_center_intensity_ratio = BottomCenterIntensityRatio(**as_dict(self.bottom_center_intensity_ratio))

        if self.bottom_right_intensity_mean is not None and not isinstance(self.bottom_right_intensity_mean, BottomRightIntensityMean):
            self.bottom_right_intensity_mean = BottomRightIntensityMean(**as_dict(self.bottom_right_intensity_mean))

        if self.bottom_right_intensity_ratio is not None and not isinstance(self.bottom_right_intensity_ratio, BottomRightIntensityRatio):
            self.bottom_right_intensity_ratio = BottomRightIntensityRatio(**as_dict(self.bottom_right_intensity_ratio))

        if self.image_name is not None and not isinstance(self.image_name, str):
            self.image_name = str(self.image_name)

        if self.image_id is not None and not isinstance(self.image_id, str):
            self.image_id = str(self.image_id)

        if self.channel_name is not None and not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self.channel_nr is not None and not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CenterRegionIntensityFraction(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterOfMassY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterOfMassY"
    class_name: ClassVar[str] = "CenterOfMassY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterOfMassY

    value: float = None

@dataclass(repr=False)
class CenterOfMassYRelative(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterOfMassX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterOfMassX"
    class_name: ClassVar[str] = "CenterOfMassX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterOfMassX

    value: float = None

@dataclass(repr=False)
class CenterOfMassXRelative(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterGeometricY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterGeometricY"
    class_name: ClassVar[str] = "CenterGeometricY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterGeometricY

    value: float = None

@dataclass(repr=False)
class CenterGeometricYRelative(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterGeometricX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterGeometricX"
    class_name: ClassVar[str] = "CenterGeometricX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterGeometricX

    value: float = None

@dataclass(repr=False)
class CenterGeometricXRelative(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterFittedY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterFittedY"
    class_name: ClassVar[str] = "CenterFittedY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterFittedY

    value: float = None

@dataclass(repr=False)
class CenterFittedYRelative(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/CenterFittedX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/CenterFittedX"
    class_name: ClassVar[str] = "CenterFittedX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CenterFittedX

    value: float = None

@dataclass(repr=False)
class CenterFittedXRelative(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxIntensity"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxIntensity"
    class_name: ClassVar[str] = "MaxIntensity"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxIntensity

    value: float = None

@dataclass(repr=False)
class MaxMinIntensityRatio(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxIntensityPosY"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxIntensityPosY"
    class_name: ClassVar[str] = "MaxIntensityPosY"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxIntensityPosY

    value: float = None

@dataclass(repr=False)
class MaxIntensityPosYRelative(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MaxIntensityPosX"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MaxIntensityPosX"
    class_name: ClassVar[str] = "MaxIntensityPosX"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MaxIntensityPosX

    value: float = None

@dataclass(repr=False)
class MaxIntensityPosXRelative(Measurement):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopLeftIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopLeftIntensityMean"
    class_name: ClassVar[str] = "TopLeftIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopLeftIntensityMean

    value: float = None

@dataclass(repr=False)
class TopLeftIntensityRatio(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopLeftIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopLeftIntensityRatio"
    class_name: ClassVar[str] = "TopLeftIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopLeftIntensityRatio

    value: float = None

@dataclass(repr=False)
class TopCenterIntensityMean(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopCenterIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopCenterIntensityMean"
    class_name: ClassVar[str] = "TopCenterIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopCenterIntensityMean

    value: float = None

@dataclass(repr=False)
class TopCenterIntensityRatio(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopCenterIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopCenterIntensityRatio"
    class_name: ClassVar[str] = "TopCenterIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopCenterIntensityRatio

    value: float = None

@dataclass(repr=False)
class TopRightIntensityMean(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopRightIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopRightIntensityMean"
    class_name: ClassVar[str] = "TopRightIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopRightIntensityMean

    value: float = None

@dataclass(repr=False)
class TopRightIntensityRatio(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/TopRightIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/TopRightIntensityRatio"
    class_name: ClassVar[str] = "TopRightIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.TopRightIntensityRatio

    value: float = None

@dataclass(repr=False)
class MiddleLeftIntensityMean(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleLeftIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleLeftIntensityMean"
    class_name: ClassVar[str] = "MiddleLeftIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleLeftIntensityMean

    value: float = None

@dataclass(repr=False)
class MiddleLeftIntensityRatio(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleLeftIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleLeftIntensityRatio"
    class_name: ClassVar[str] = "MiddleLeftIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleLeftIntensityRatio

    value: float = None

@dataclass(repr=False)
class MiddleCenterIntensityMean(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleCenterIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleCenterIntensityMean"
    class_name: ClassVar[str] = "MiddleCenterIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleCenterIntensityMean

    value: float = None

@dataclass(repr=False)
class MiddleCenterIntensityRatio(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleCenterIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleCenterIntensityRatio"
    class_name: ClassVar[str] = "MiddleCenterIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleCenterIntensityRatio

    value: float = None

@dataclass(repr=False)
class MiddleRightIntensityMean(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleRightIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleRightIntensityMean"
    class_name: ClassVar[str] = "MiddleRightIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleRightIntensityMean

    value: float = None

@dataclass(repr=False)
class MiddleRightIntensityRatio(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/MiddleRightIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/MiddleRightIntensityRatio"
    class_name: ClassVar[str] = "MiddleRightIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.MiddleRightIntensityRatio

    value: float = None

@dataclass(repr=False)
class BottomLeftIntensityMean(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomLeftIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomLeftIntensityMean"
    class_name: ClassVar[str] = "BottomLeftIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomLeftIntensityMean

    value: float = None

@dataclass(repr=False)
class BottomLeftIntensityRatio(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomLeftIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomLeftIntensityRatio"
    class_name: ClassVar[str] = "BottomLeftIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomLeftIntensityRatio

    value: float = None

@dataclass(repr=False)
class BottomCenterIntensityMean(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomCenterIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomCenterIntensityMean"
    class_name: ClassVar[str] = "BottomCenterIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomCenterIntensityMean

    value: float = None

@dataclass(repr=False)
class BottomCenterIntensityRatio(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomCenterIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomCenterIntensityRatio"
    class_name: ClassVar[str] = "BottomCenterIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomCenterIntensityRatio

    value: float = None

@dataclass(repr=False)
class BottomRightIntensityMean(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomRightIntensityMean"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomRightIntensityMean"
    class_name: ClassVar[str] = "BottomRightIntensityMean"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomRightIntensityMean

    value: float = None

@dataclass(repr=False)
class BottomRightIntensityRatio(Measurement):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/field_illumination/BottomRightIntensityRatio"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/field_illumination/BottomRightIntensityRatio"
    class_name: ClassVar[str] = "BottomRightIntensityRatio"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.BottomRightIntensityRatio

    value: float = None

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

    microscope: Union[dict, Microscope] = None
    input_data: Union[dict, "PSFBeadsInputData"] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, "PSFBeadsInputParameters"]] = None
    output: Optional[Union[dict, "PSFBeadsOutput"]] = None
    sample: Optional[Union[dict, "PSFBeads"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, PSFBeadsInputData):
            self.input_data = PSFBeadsInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, PSFBeadsInputParameters):
            self.input_parameters = PSFBeadsInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, PSFBeadsOutput):
            self.output = PSFBeadsOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, PSFBeads):
            self.sample = PSFBeads(**as_dict(self.sample))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PSFBeadsInputData(MetricsInputData):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/PSFBeadsInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/PSFBeadsInputData"
    class_name: ClassVar[str] = "PSFBeadsInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PSFBeadsInputData

    psf_beads_images: Union[Union[dict, Image], list[Union[dict, Image]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.psf_beads_images):
            self.MissingRequiredField("psf_beads_images")
        self._normalize_inlined_as_list(slot_name="psf_beads_images", slot_type=Image, key_name="shape_x", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PSFBeadsInputParameters(MetricsInputParameters):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/PSFBeadsOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/PSFBeadsOutput"
    class_name: ClassVar[str] = "PSFBeadsOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PSFBeadsOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    key_measurements: Union[Union[dict, "PSFBeadsKeyMeasurement"], list[Union[dict, "PSFBeadsKeyMeasurement"]]] = None
    validated: Union[bool, Bool] = False
    analyzed_bead_centers: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_lateral_edge: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_self_proximity: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_axial_edge: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_outlier: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    bead_properties: Optional[Union[dict, Table]] = None
    considered_bead_centers_z_fit_airy_quality: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_y_fit_airy_quality: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_x_fit_airy_quality: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_z_fit_gaussian_quality: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_y_fit_gaussian_quality: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_x_fit_gaussian_quality: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    bead_profiles_z: Optional[Union[dict, Table]] = None
    bead_profiles_y: Optional[Union[dict, Table]] = None
    bead_profiles_x: Optional[Union[dict, Table]] = None
    average_bead: Optional[Union[dict, Image]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.key_measurements):
            self.MissingRequiredField("key_measurements")
        if not isinstance(self.key_measurements, list):
            self.key_measurements = [self.key_measurements] if self.key_measurements is not None else []
        self.key_measurements = [v if isinstance(v, PSFBeadsKeyMeasurement) else PSFBeadsKeyMeasurement(**as_dict(v)) for v in self.key_measurements]

        if not isinstance(self.analyzed_bead_centers, list):
            self.analyzed_bead_centers = [self.analyzed_bead_centers] if self.analyzed_bead_centers is not None else []
        self.analyzed_bead_centers = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.analyzed_bead_centers]

        if not isinstance(self.considered_bead_centers_lateral_edge, list):
            self.considered_bead_centers_lateral_edge = [self.considered_bead_centers_lateral_edge] if self.considered_bead_centers_lateral_edge is not None else []
        self.considered_bead_centers_lateral_edge = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_lateral_edge]

        if not isinstance(self.considered_bead_centers_self_proximity, list):
            self.considered_bead_centers_self_proximity = [self.considered_bead_centers_self_proximity] if self.considered_bead_centers_self_proximity is not None else []
        self.considered_bead_centers_self_proximity = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_self_proximity]

        if not isinstance(self.considered_bead_centers_axial_edge, list):
            self.considered_bead_centers_axial_edge = [self.considered_bead_centers_axial_edge] if self.considered_bead_centers_axial_edge is not None else []
        self.considered_bead_centers_axial_edge = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_axial_edge]

        if not isinstance(self.considered_bead_centers_outlier, list):
            self.considered_bead_centers_outlier = [self.considered_bead_centers_outlier] if self.considered_bead_centers_outlier is not None else []
        self.considered_bead_centers_outlier = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_outlier]

        if self.bead_properties is not None and not isinstance(self.bead_properties, Table):
            self.bead_properties = Table(**as_dict(self.bead_properties))

        if not isinstance(self.considered_bead_centers_z_fit_airy_quality, list):
            self.considered_bead_centers_z_fit_airy_quality = [self.considered_bead_centers_z_fit_airy_quality] if self.considered_bead_centers_z_fit_airy_quality is not None else []
        self.considered_bead_centers_z_fit_airy_quality = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_z_fit_airy_quality]

        if not isinstance(self.considered_bead_centers_y_fit_airy_quality, list):
            self.considered_bead_centers_y_fit_airy_quality = [self.considered_bead_centers_y_fit_airy_quality] if self.considered_bead_centers_y_fit_airy_quality is not None else []
        self.considered_bead_centers_y_fit_airy_quality = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_y_fit_airy_quality]

        if not isinstance(self.considered_bead_centers_x_fit_airy_quality, list):
            self.considered_bead_centers_x_fit_airy_quality = [self.considered_bead_centers_x_fit_airy_quality] if self.considered_bead_centers_x_fit_airy_quality is not None else []
        self.considered_bead_centers_x_fit_airy_quality = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_x_fit_airy_quality]

        if not isinstance(self.considered_bead_centers_z_fit_gaussian_quality, list):
            self.considered_bead_centers_z_fit_gaussian_quality = [self.considered_bead_centers_z_fit_gaussian_quality] if self.considered_bead_centers_z_fit_gaussian_quality is not None else []
        self.considered_bead_centers_z_fit_gaussian_quality = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_z_fit_gaussian_quality]

        if not isinstance(self.considered_bead_centers_y_fit_gaussian_quality, list):
            self.considered_bead_centers_y_fit_gaussian_quality = [self.considered_bead_centers_y_fit_gaussian_quality] if self.considered_bead_centers_y_fit_gaussian_quality is not None else []
        self.considered_bead_centers_y_fit_gaussian_quality = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_y_fit_gaussian_quality]

        if not isinstance(self.considered_bead_centers_x_fit_gaussian_quality, list):
            self.considered_bead_centers_x_fit_gaussian_quality = [self.considered_bead_centers_x_fit_gaussian_quality] if self.considered_bead_centers_x_fit_gaussian_quality is not None else []
        self.considered_bead_centers_x_fit_gaussian_quality = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_x_fit_gaussian_quality]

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
class PSFBeadsKeyMeasurement(MeasurementsSeries):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/psf_beads/PSFBeadsKeyMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/psf_beads/PSFBeadsKeyMeasurement"
    class_name: ClassVar[str] = "PSFBeadsKeyMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PSFBeadsKeyMeasurement

    total_bead_count: Optional[int] = None
    considered_valid_count: Optional[int] = None
    considered_self_proximity_count: Optional[int] = None
    considered_lateral_edge_count: Optional[int] = None
    considered_axial_edge_count: Optional[int] = None
    considered_intensity_std_outlier_count: Optional[int] = None
    considered_bad_fit_airy_z_count: Optional[int] = None
    considered_bad_fit_airy_y_count: Optional[int] = None
    considered_bad_fit_airy_x_count: Optional[int] = None
    considered_bad_fit_gaussian_z_count: Optional[int] = None
    considered_bad_fit_gaussian_y_count: Optional[int] = None
    considered_bad_fit_gaussian_x_count: Optional[int] = None
    intensity_integrated_mean: Optional[float] = None
    intensity_integrated_median: Optional[float] = None
    intensity_integrated_std: Optional[float] = None
    intensity_max_mean: Optional[float] = None
    intensity_max_median: Optional[float] = None
    intensity_max_std: Optional[float] = None
    intensity_min_mean: Optional[float] = None
    intensity_min_median: Optional[float] = None
    intensity_min_std: Optional[float] = None
    intensity_std_mean: Optional[float] = None
    intensity_std_median: Optional[float] = None
    intensity_std_std: Optional[float] = None
    fit_airy_r2_z_mean: Optional[float] = None
    fit_airy_r2_z_median: Optional[float] = None
    fit_airy_r2_z_std: Optional[float] = None
    fit_airy_r2_y_mean: Optional[float] = None
    fit_airy_r2_y_median: Optional[float] = None
    fit_airy_r2_y_std: Optional[float] = None
    fit_airy_r2_x_mean: Optional[float] = None
    fit_airy_r2_x_median: Optional[float] = None
    fit_airy_r2_x_std: Optional[float] = None
    fit_gaussian_r2_z_mean: Optional[float] = None
    fit_gaussian_r2_z_median: Optional[float] = None
    fit_gaussian_r2_z_std: Optional[float] = None
    fit_gaussian_r2_y_mean: Optional[float] = None
    fit_gaussian_r2_y_median: Optional[float] = None
    fit_gaussian_r2_y_std: Optional[float] = None
    fit_gaussian_r2_x_mean: Optional[float] = None
    fit_gaussian_r2_x_median: Optional[float] = None
    fit_gaussian_r2_x_std: Optional[float] = None
    fwhm_pixel_z_mean: Optional[float] = None
    fwhm_pixel_z_median: Optional[float] = None
    fwhm_pixel_z_std: Optional[float] = None
    fwhm_pixel_y_mean: Optional[float] = None
    fwhm_pixel_y_median: Optional[float] = None
    fwhm_pixel_y_std: Optional[float] = None
    fwhm_pixel_x_mean: Optional[float] = None
    fwhm_pixel_x_median: Optional[float] = None
    fwhm_pixel_x_std: Optional[float] = None
    fwhm_micron_z_mean: Optional[float] = None
    fwhm_micron_z_median: Optional[float] = None
    fwhm_micron_z_std: Optional[float] = None
    fwhm_micron_y_mean: Optional[float] = None
    fwhm_micron_y_median: Optional[float] = None
    fwhm_micron_y_std: Optional[float] = None
    fwhm_micron_x_mean: Optional[float] = None
    fwhm_micron_x_median: Optional[float] = None
    fwhm_micron_x_std: Optional[float] = None
    fwhm_lateral_asymmetry_ratio_mean: Optional[float] = None
    fwhm_lateral_asymmetry_ratio_median: Optional[float] = None
    fwhm_lateral_asymmetry_ratio_std: Optional[float] = None
    fwhm_axial_asymmetry_ratio_mean: Optional[float] = None
    fwhm_axial_asymmetry_ratio_median: Optional[float] = None
    fwhm_axial_asymmetry_ratio_std: Optional[float] = None
    average_bead_fit_airy_r2_z: Optional[float] = None
    average_bead_fit_airy_r2_y: Optional[float] = None
    average_bead_fit_airy_r2_x: Optional[float] = None
    average_bead_fit_gaussian_r2_z: Optional[float] = None
    average_bead_fit_gaussian_r2_y: Optional[float] = None
    average_bead_fit_gaussian_r2_x: Optional[float] = None
    average_bead_fwhm_pixel_z: Optional[float] = None
    average_bead_fwhm_pixel_y: Optional[float] = None
    average_bead_fwhm_pixel_x: Optional[float] = None
    average_bead_fwhm_micron_z: Optional[float] = None
    average_bead_fwhm_micron_y: Optional[float] = None
    average_bead_fwhm_micron_x: Optional[float] = None
    average_bead_fwhm_lateral_asymmetry_ratio: Optional[float] = None
    average_bead_fwhm_axial_asymmetry_ratio: Optional[float] = None
    average_bead_intensity_integrated: Optional[float] = None
    average_bead_intensity_max: Optional[float] = None
    average_bead_intensity_min: Optional[float] = None
    average_bead_intensity_std: Optional[float] = None
    channel_name: Optional[str] = None
    channel_nr: Optional[int] = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.total_bead_count is not None and not isinstance(self.total_bead_count, int):
            self.total_bead_count = int(self.total_bead_count)

        if self.considered_valid_count is not None and not isinstance(self.considered_valid_count, int):
            self.considered_valid_count = int(self.considered_valid_count)

        if self.considered_self_proximity_count is not None and not isinstance(self.considered_self_proximity_count, int):
            self.considered_self_proximity_count = int(self.considered_self_proximity_count)

        if self.considered_lateral_edge_count is not None and not isinstance(self.considered_lateral_edge_count, int):
            self.considered_lateral_edge_count = int(self.considered_lateral_edge_count)

        if self.considered_axial_edge_count is not None and not isinstance(self.considered_axial_edge_count, int):
            self.considered_axial_edge_count = int(self.considered_axial_edge_count)

        if self.considered_intensity_std_outlier_count is not None and not isinstance(self.considered_intensity_std_outlier_count, int):
            self.considered_intensity_std_outlier_count = int(self.considered_intensity_std_outlier_count)

        if self.considered_bad_fit_airy_z_count is not None and not isinstance(self.considered_bad_fit_airy_z_count, int):
            self.considered_bad_fit_airy_z_count = int(self.considered_bad_fit_airy_z_count)

        if self.considered_bad_fit_airy_y_count is not None and not isinstance(self.considered_bad_fit_airy_y_count, int):
            self.considered_bad_fit_airy_y_count = int(self.considered_bad_fit_airy_y_count)

        if self.considered_bad_fit_airy_x_count is not None and not isinstance(self.considered_bad_fit_airy_x_count, int):
            self.considered_bad_fit_airy_x_count = int(self.considered_bad_fit_airy_x_count)

        if self.considered_bad_fit_gaussian_z_count is not None and not isinstance(self.considered_bad_fit_gaussian_z_count, int):
            self.considered_bad_fit_gaussian_z_count = int(self.considered_bad_fit_gaussian_z_count)

        if self.considered_bad_fit_gaussian_y_count is not None and not isinstance(self.considered_bad_fit_gaussian_y_count, int):
            self.considered_bad_fit_gaussian_y_count = int(self.considered_bad_fit_gaussian_y_count)

        if self.considered_bad_fit_gaussian_x_count is not None and not isinstance(self.considered_bad_fit_gaussian_x_count, int):
            self.considered_bad_fit_gaussian_x_count = int(self.considered_bad_fit_gaussian_x_count)

        if self.intensity_integrated_mean is not None and not isinstance(self.intensity_integrated_mean, float):
            self.intensity_integrated_mean = float(self.intensity_integrated_mean)

        if self.intensity_integrated_median is not None and not isinstance(self.intensity_integrated_median, float):
            self.intensity_integrated_median = float(self.intensity_integrated_median)

        if self.intensity_integrated_std is not None and not isinstance(self.intensity_integrated_std, float):
            self.intensity_integrated_std = float(self.intensity_integrated_std)

        if self.intensity_max_mean is not None and not isinstance(self.intensity_max_mean, float):
            self.intensity_max_mean = float(self.intensity_max_mean)

        if self.intensity_max_median is not None and not isinstance(self.intensity_max_median, float):
            self.intensity_max_median = float(self.intensity_max_median)

        if self.intensity_max_std is not None and not isinstance(self.intensity_max_std, float):
            self.intensity_max_std = float(self.intensity_max_std)

        if self.intensity_min_mean is not None and not isinstance(self.intensity_min_mean, float):
            self.intensity_min_mean = float(self.intensity_min_mean)

        if self.intensity_min_median is not None and not isinstance(self.intensity_min_median, float):
            self.intensity_min_median = float(self.intensity_min_median)

        if self.intensity_min_std is not None and not isinstance(self.intensity_min_std, float):
            self.intensity_min_std = float(self.intensity_min_std)

        if self.intensity_std_mean is not None and not isinstance(self.intensity_std_mean, float):
            self.intensity_std_mean = float(self.intensity_std_mean)

        if self.intensity_std_median is not None and not isinstance(self.intensity_std_median, float):
            self.intensity_std_median = float(self.intensity_std_median)

        if self.intensity_std_std is not None and not isinstance(self.intensity_std_std, float):
            self.intensity_std_std = float(self.intensity_std_std)

        if self.fit_airy_r2_z_mean is not None and not isinstance(self.fit_airy_r2_z_mean, float):
            self.fit_airy_r2_z_mean = float(self.fit_airy_r2_z_mean)

        if self.fit_airy_r2_z_median is not None and not isinstance(self.fit_airy_r2_z_median, float):
            self.fit_airy_r2_z_median = float(self.fit_airy_r2_z_median)

        if self.fit_airy_r2_z_std is not None and not isinstance(self.fit_airy_r2_z_std, float):
            self.fit_airy_r2_z_std = float(self.fit_airy_r2_z_std)

        if self.fit_airy_r2_y_mean is not None and not isinstance(self.fit_airy_r2_y_mean, float):
            self.fit_airy_r2_y_mean = float(self.fit_airy_r2_y_mean)

        if self.fit_airy_r2_y_median is not None and not isinstance(self.fit_airy_r2_y_median, float):
            self.fit_airy_r2_y_median = float(self.fit_airy_r2_y_median)

        if self.fit_airy_r2_y_std is not None and not isinstance(self.fit_airy_r2_y_std, float):
            self.fit_airy_r2_y_std = float(self.fit_airy_r2_y_std)

        if self.fit_airy_r2_x_mean is not None and not isinstance(self.fit_airy_r2_x_mean, float):
            self.fit_airy_r2_x_mean = float(self.fit_airy_r2_x_mean)

        if self.fit_airy_r2_x_median is not None and not isinstance(self.fit_airy_r2_x_median, float):
            self.fit_airy_r2_x_median = float(self.fit_airy_r2_x_median)

        if self.fit_airy_r2_x_std is not None and not isinstance(self.fit_airy_r2_x_std, float):
            self.fit_airy_r2_x_std = float(self.fit_airy_r2_x_std)

        if self.fit_gaussian_r2_z_mean is not None and not isinstance(self.fit_gaussian_r2_z_mean, float):
            self.fit_gaussian_r2_z_mean = float(self.fit_gaussian_r2_z_mean)

        if self.fit_gaussian_r2_z_median is not None and not isinstance(self.fit_gaussian_r2_z_median, float):
            self.fit_gaussian_r2_z_median = float(self.fit_gaussian_r2_z_median)

        if self.fit_gaussian_r2_z_std is not None and not isinstance(self.fit_gaussian_r2_z_std, float):
            self.fit_gaussian_r2_z_std = float(self.fit_gaussian_r2_z_std)

        if self.fit_gaussian_r2_y_mean is not None and not isinstance(self.fit_gaussian_r2_y_mean, float):
            self.fit_gaussian_r2_y_mean = float(self.fit_gaussian_r2_y_mean)

        if self.fit_gaussian_r2_y_median is not None and not isinstance(self.fit_gaussian_r2_y_median, float):
            self.fit_gaussian_r2_y_median = float(self.fit_gaussian_r2_y_median)

        if self.fit_gaussian_r2_y_std is not None and not isinstance(self.fit_gaussian_r2_y_std, float):
            self.fit_gaussian_r2_y_std = float(self.fit_gaussian_r2_y_std)

        if self.fit_gaussian_r2_x_mean is not None and not isinstance(self.fit_gaussian_r2_x_mean, float):
            self.fit_gaussian_r2_x_mean = float(self.fit_gaussian_r2_x_mean)

        if self.fit_gaussian_r2_x_median is not None and not isinstance(self.fit_gaussian_r2_x_median, float):
            self.fit_gaussian_r2_x_median = float(self.fit_gaussian_r2_x_median)

        if self.fit_gaussian_r2_x_std is not None and not isinstance(self.fit_gaussian_r2_x_std, float):
            self.fit_gaussian_r2_x_std = float(self.fit_gaussian_r2_x_std)

        if self.fwhm_pixel_z_mean is not None and not isinstance(self.fwhm_pixel_z_mean, float):
            self.fwhm_pixel_z_mean = float(self.fwhm_pixel_z_mean)

        if self.fwhm_pixel_z_median is not None and not isinstance(self.fwhm_pixel_z_median, float):
            self.fwhm_pixel_z_median = float(self.fwhm_pixel_z_median)

        if self.fwhm_pixel_z_std is not None and not isinstance(self.fwhm_pixel_z_std, float):
            self.fwhm_pixel_z_std = float(self.fwhm_pixel_z_std)

        if self.fwhm_pixel_y_mean is not None and not isinstance(self.fwhm_pixel_y_mean, float):
            self.fwhm_pixel_y_mean = float(self.fwhm_pixel_y_mean)

        if self.fwhm_pixel_y_median is not None and not isinstance(self.fwhm_pixel_y_median, float):
            self.fwhm_pixel_y_median = float(self.fwhm_pixel_y_median)

        if self.fwhm_pixel_y_std is not None and not isinstance(self.fwhm_pixel_y_std, float):
            self.fwhm_pixel_y_std = float(self.fwhm_pixel_y_std)

        if self.fwhm_pixel_x_mean is not None and not isinstance(self.fwhm_pixel_x_mean, float):
            self.fwhm_pixel_x_mean = float(self.fwhm_pixel_x_mean)

        if self.fwhm_pixel_x_median is not None and not isinstance(self.fwhm_pixel_x_median, float):
            self.fwhm_pixel_x_median = float(self.fwhm_pixel_x_median)

        if self.fwhm_pixel_x_std is not None and not isinstance(self.fwhm_pixel_x_std, float):
            self.fwhm_pixel_x_std = float(self.fwhm_pixel_x_std)

        if self.fwhm_micron_z_mean is not None and not isinstance(self.fwhm_micron_z_mean, float):
            self.fwhm_micron_z_mean = float(self.fwhm_micron_z_mean)

        if self.fwhm_micron_z_median is not None and not isinstance(self.fwhm_micron_z_median, float):
            self.fwhm_micron_z_median = float(self.fwhm_micron_z_median)

        if self.fwhm_micron_z_std is not None and not isinstance(self.fwhm_micron_z_std, float):
            self.fwhm_micron_z_std = float(self.fwhm_micron_z_std)

        if self.fwhm_micron_y_mean is not None and not isinstance(self.fwhm_micron_y_mean, float):
            self.fwhm_micron_y_mean = float(self.fwhm_micron_y_mean)

        if self.fwhm_micron_y_median is not None and not isinstance(self.fwhm_micron_y_median, float):
            self.fwhm_micron_y_median = float(self.fwhm_micron_y_median)

        if self.fwhm_micron_y_std is not None and not isinstance(self.fwhm_micron_y_std, float):
            self.fwhm_micron_y_std = float(self.fwhm_micron_y_std)

        if self.fwhm_micron_x_mean is not None and not isinstance(self.fwhm_micron_x_mean, float):
            self.fwhm_micron_x_mean = float(self.fwhm_micron_x_mean)

        if self.fwhm_micron_x_median is not None and not isinstance(self.fwhm_micron_x_median, float):
            self.fwhm_micron_x_median = float(self.fwhm_micron_x_median)

        if self.fwhm_micron_x_std is not None and not isinstance(self.fwhm_micron_x_std, float):
            self.fwhm_micron_x_std = float(self.fwhm_micron_x_std)

        if self.fwhm_lateral_asymmetry_ratio_mean is not None and not isinstance(self.fwhm_lateral_asymmetry_ratio_mean, float):
            self.fwhm_lateral_asymmetry_ratio_mean = float(self.fwhm_lateral_asymmetry_ratio_mean)

        if self.fwhm_lateral_asymmetry_ratio_median is not None and not isinstance(self.fwhm_lateral_asymmetry_ratio_median, float):
            self.fwhm_lateral_asymmetry_ratio_median = float(self.fwhm_lateral_asymmetry_ratio_median)

        if self.fwhm_lateral_asymmetry_ratio_std is not None and not isinstance(self.fwhm_lateral_asymmetry_ratio_std, float):
            self.fwhm_lateral_asymmetry_ratio_std = float(self.fwhm_lateral_asymmetry_ratio_std)

        if self.fwhm_axial_asymmetry_ratio_mean is not None and not isinstance(self.fwhm_axial_asymmetry_ratio_mean, float):
            self.fwhm_axial_asymmetry_ratio_mean = float(self.fwhm_axial_asymmetry_ratio_mean)

        if self.fwhm_axial_asymmetry_ratio_median is not None and not isinstance(self.fwhm_axial_asymmetry_ratio_median, float):
            self.fwhm_axial_asymmetry_ratio_median = float(self.fwhm_axial_asymmetry_ratio_median)

        if self.fwhm_axial_asymmetry_ratio_std is not None and not isinstance(self.fwhm_axial_asymmetry_ratio_std, float):
            self.fwhm_axial_asymmetry_ratio_std = float(self.fwhm_axial_asymmetry_ratio_std)

        if self.average_bead_fit_airy_r2_z is not None and not isinstance(self.average_bead_fit_airy_r2_z, float):
            self.average_bead_fit_airy_r2_z = float(self.average_bead_fit_airy_r2_z)

        if self.average_bead_fit_airy_r2_y is not None and not isinstance(self.average_bead_fit_airy_r2_y, float):
            self.average_bead_fit_airy_r2_y = float(self.average_bead_fit_airy_r2_y)

        if self.average_bead_fit_airy_r2_x is not None and not isinstance(self.average_bead_fit_airy_r2_x, float):
            self.average_bead_fit_airy_r2_x = float(self.average_bead_fit_airy_r2_x)

        if self.average_bead_fit_gaussian_r2_z is not None and not isinstance(self.average_bead_fit_gaussian_r2_z, float):
            self.average_bead_fit_gaussian_r2_z = float(self.average_bead_fit_gaussian_r2_z)

        if self.average_bead_fit_gaussian_r2_y is not None and not isinstance(self.average_bead_fit_gaussian_r2_y, float):
            self.average_bead_fit_gaussian_r2_y = float(self.average_bead_fit_gaussian_r2_y)

        if self.average_bead_fit_gaussian_r2_x is not None and not isinstance(self.average_bead_fit_gaussian_r2_x, float):
            self.average_bead_fit_gaussian_r2_x = float(self.average_bead_fit_gaussian_r2_x)

        if self.average_bead_fwhm_pixel_z is not None and not isinstance(self.average_bead_fwhm_pixel_z, float):
            self.average_bead_fwhm_pixel_z = float(self.average_bead_fwhm_pixel_z)

        if self.average_bead_fwhm_pixel_y is not None and not isinstance(self.average_bead_fwhm_pixel_y, float):
            self.average_bead_fwhm_pixel_y = float(self.average_bead_fwhm_pixel_y)

        if self.average_bead_fwhm_pixel_x is not None and not isinstance(self.average_bead_fwhm_pixel_x, float):
            self.average_bead_fwhm_pixel_x = float(self.average_bead_fwhm_pixel_x)

        if self.average_bead_fwhm_micron_z is not None and not isinstance(self.average_bead_fwhm_micron_z, float):
            self.average_bead_fwhm_micron_z = float(self.average_bead_fwhm_micron_z)

        if self.average_bead_fwhm_micron_y is not None and not isinstance(self.average_bead_fwhm_micron_y, float):
            self.average_bead_fwhm_micron_y = float(self.average_bead_fwhm_micron_y)

        if self.average_bead_fwhm_micron_x is not None and not isinstance(self.average_bead_fwhm_micron_x, float):
            self.average_bead_fwhm_micron_x = float(self.average_bead_fwhm_micron_x)

        if self.average_bead_fwhm_lateral_asymmetry_ratio is not None and not isinstance(self.average_bead_fwhm_lateral_asymmetry_ratio, float):
            self.average_bead_fwhm_lateral_asymmetry_ratio = float(self.average_bead_fwhm_lateral_asymmetry_ratio)

        if self.average_bead_fwhm_axial_asymmetry_ratio is not None and not isinstance(self.average_bead_fwhm_axial_asymmetry_ratio, float):
            self.average_bead_fwhm_axial_asymmetry_ratio = float(self.average_bead_fwhm_axial_asymmetry_ratio)

        if self.average_bead_intensity_integrated is not None and not isinstance(self.average_bead_intensity_integrated, float):
            self.average_bead_intensity_integrated = float(self.average_bead_intensity_integrated)

        if self.average_bead_intensity_max is not None and not isinstance(self.average_bead_intensity_max, float):
            self.average_bead_intensity_max = float(self.average_bead_intensity_max)

        if self.average_bead_intensity_min is not None and not isinstance(self.average_bead_intensity_min, float):
            self.average_bead_intensity_min = float(self.average_bead_intensity_min)

        if self.average_bead_intensity_std is not None and not isinstance(self.average_bead_intensity_std, float):
            self.average_bead_intensity_std = float(self.average_bead_intensity_std)

        if self.channel_name is not None and not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self.channel_nr is not None and not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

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

    microscope: Union[dict, Microscope] = None
    input_data: Union[dict, "CoRegistrationInputData"] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, "CoRegistrationInputParameters"]] = None
    output: Optional[Union[dict, "CoRegistrationOutput"]] = None
    sample: Optional[Union[dict, "MultiWavelengthBeads"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, CoRegistrationInputData):
            self.input_data = CoRegistrationInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, CoRegistrationInputParameters):
            self.input_parameters = CoRegistrationInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, CoRegistrationOutput):
            self.output = CoRegistrationOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, MultiWavelengthBeads):
            self.sample = MultiWavelengthBeads(**as_dict(self.sample))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CoRegistrationInputData(MetricsInputData):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/CoRegistrationInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/CoRegistrationInputData"
    class_name: ClassVar[str] = "CoRegistrationInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CoRegistrationInputData

    multiwavelength_beads_images: Union[Union[dict, Image], list[Union[dict, Image]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.multiwavelength_beads_images):
            self.MissingRequiredField("multiwavelength_beads_images")
        self._normalize_inlined_as_list(slot_name="multiwavelength_beads_images", slot_type=Image, key_name="shape_x", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CoRegistrationInputParameters(MetricsInputParameters):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/CoRegistrationInputParameters"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/CoRegistrationInputParameters"
    class_name: ClassVar[str] = "CoRegistrationInputParameters"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CoRegistrationInputParameters

    reference_channel_nr: int = 0
    min_lateral_distance_px: float = 20
    min_axial_distance_px: float = 20
    sigma_min: float = 1.0
    sigma_max: float = 5.0
    snr_threshold: float = 10.0
    fitting_gaussian_r2_threshold: float = 0.95
    robust_z_score_threshold: float = 2.0
    bit_depth: Optional[int] = None
    saturation_threshold: Optional[float] = 0.01

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.reference_channel_nr):
            self.MissingRequiredField("reference_channel_nr")
        if not isinstance(self.reference_channel_nr, int):
            self.reference_channel_nr = int(self.reference_channel_nr)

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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/CoRegistrationOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/CoRegistrationOutput"
    class_name: ClassVar[str] = "CoRegistrationOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CoRegistrationOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    key_measurements: Union[Union[dict, "CoRegistrationKeyMeasurement"], list[Union[dict, "CoRegistrationKeyMeasurement"]]] = None
    validated: Union[bool, Bool] = False
    analyzed_bead_centers: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_lateral_edge: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_self_proximity: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_axial_edge: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    considered_bead_centers_outlier: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    bead_properties: Optional[Union[dict, Table]] = None
    image_properties: Optional[Union[dict, Table]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.key_measurements):
            self.MissingRequiredField("key_measurements")
        self._normalize_inlined_as_list(slot_name="key_measurements", slot_type=CoRegistrationKeyMeasurement, key_name="reference_channel_nr", keyed=False)

        if not isinstance(self.analyzed_bead_centers, list):
            self.analyzed_bead_centers = [self.analyzed_bead_centers] if self.analyzed_bead_centers is not None else []
        self.analyzed_bead_centers = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.analyzed_bead_centers]

        if not isinstance(self.considered_bead_centers_lateral_edge, list):
            self.considered_bead_centers_lateral_edge = [self.considered_bead_centers_lateral_edge] if self.considered_bead_centers_lateral_edge is not None else []
        self.considered_bead_centers_lateral_edge = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_lateral_edge]

        if not isinstance(self.considered_bead_centers_self_proximity, list):
            self.considered_bead_centers_self_proximity = [self.considered_bead_centers_self_proximity] if self.considered_bead_centers_self_proximity is not None else []
        self.considered_bead_centers_self_proximity = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_self_proximity]

        if not isinstance(self.considered_bead_centers_axial_edge, list):
            self.considered_bead_centers_axial_edge = [self.considered_bead_centers_axial_edge] if self.considered_bead_centers_axial_edge is not None else []
        self.considered_bead_centers_axial_edge = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_axial_edge]

        if not isinstance(self.considered_bead_centers_outlier, list):
            self.considered_bead_centers_outlier = [self.considered_bead_centers_outlier] if self.considered_bead_centers_outlier is not None else []
        self.considered_bead_centers_outlier = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.considered_bead_centers_outlier]

        if self.bead_properties is not None and not isinstance(self.bead_properties, Table):
            self.bead_properties = Table(**as_dict(self.bead_properties))

        if self.image_properties is not None and not isinstance(self.image_properties, Table):
            self.image_properties = Table(**as_dict(self.image_properties))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CoRegistrationKeyMeasurement(MeasurementsSeries):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/coregistration/CoRegistrationKeyMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/coregistration/CoRegistrationKeyMeasurement"
    class_name: ClassVar[str] = "CoRegistrationKeyMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.CoRegistrationKeyMeasurement

    reference_channel_nr: int = 0
    reference_channel_name: Optional[str] = None
    total_bead_count: Optional[int] = None
    considered_valid_count: Optional[int] = None
    considered_self_proximity_count: Optional[int] = None
    considered_lateral_edge_count: Optional[int] = None
    considered_axial_edge_count: Optional[int] = None
    considered_outlier_count: Optional[int] = None
    translation_abs_mean_pixel_x: Optional[float] = None
    translation_abs_median_pixel_x: Optional[float] = None
    translation_abs_std_pixel_x: Optional[float] = None
    translation_abs_mean_pixel_y: Optional[float] = None
    translation_abs_median_pixel_y: Optional[float] = None
    translation_abs_std_pixel_y: Optional[float] = None
    translation_abs_mean_pixel_z: Optional[float] = None
    translation_abs_median_pixel_z: Optional[float] = None
    translation_abs_std_pixel_z: Optional[float] = None
    translation_abs_mean_micron_x: Optional[float] = None
    translation_abs_median_micron_x: Optional[float] = None
    translation_abs_std_micron_x: Optional[float] = None
    translation_abs_mean_micron_y: Optional[float] = None
    translation_abs_median_micron_y: Optional[float] = None
    translation_abs_std_micron_y: Optional[float] = None
    translation_abs_mean_micron_z: Optional[float] = None
    translation_abs_median_micron_z: Optional[float] = None
    translation_abs_std_micron_z: Optional[float] = None
    distance_mean_micron_3d: Optional[float] = None
    distance_median_micron_3d: Optional[float] = None
    distance_std_micron_3d: Optional[float] = None
    rotation_z_mean: Optional[float] = None
    channel_name: Optional[str] = None
    channel_nr: Optional[int] = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.reference_channel_nr):
            self.MissingRequiredField("reference_channel_nr")
        if not isinstance(self.reference_channel_nr, int):
            self.reference_channel_nr = int(self.reference_channel_nr)

        if self.reference_channel_name is not None and not isinstance(self.reference_channel_name, str):
            self.reference_channel_name = str(self.reference_channel_name)

        if self.total_bead_count is not None and not isinstance(self.total_bead_count, int):
            self.total_bead_count = int(self.total_bead_count)

        if self.considered_valid_count is not None and not isinstance(self.considered_valid_count, int):
            self.considered_valid_count = int(self.considered_valid_count)

        if self.considered_self_proximity_count is not None and not isinstance(self.considered_self_proximity_count, int):
            self.considered_self_proximity_count = int(self.considered_self_proximity_count)

        if self.considered_lateral_edge_count is not None and not isinstance(self.considered_lateral_edge_count, int):
            self.considered_lateral_edge_count = int(self.considered_lateral_edge_count)

        if self.considered_axial_edge_count is not None and not isinstance(self.considered_axial_edge_count, int):
            self.considered_axial_edge_count = int(self.considered_axial_edge_count)

        if self.considered_outlier_count is not None and not isinstance(self.considered_outlier_count, int):
            self.considered_outlier_count = int(self.considered_outlier_count)

        if self.translation_abs_mean_pixel_x is not None and not isinstance(self.translation_abs_mean_pixel_x, float):
            self.translation_abs_mean_pixel_x = float(self.translation_abs_mean_pixel_x)

        if self.translation_abs_median_pixel_x is not None and not isinstance(self.translation_abs_median_pixel_x, float):
            self.translation_abs_median_pixel_x = float(self.translation_abs_median_pixel_x)

        if self.translation_abs_std_pixel_x is not None and not isinstance(self.translation_abs_std_pixel_x, float):
            self.translation_abs_std_pixel_x = float(self.translation_abs_std_pixel_x)

        if self.translation_abs_mean_pixel_y is not None and not isinstance(self.translation_abs_mean_pixel_y, float):
            self.translation_abs_mean_pixel_y = float(self.translation_abs_mean_pixel_y)

        if self.translation_abs_median_pixel_y is not None and not isinstance(self.translation_abs_median_pixel_y, float):
            self.translation_abs_median_pixel_y = float(self.translation_abs_median_pixel_y)

        if self.translation_abs_std_pixel_y is not None and not isinstance(self.translation_abs_std_pixel_y, float):
            self.translation_abs_std_pixel_y = float(self.translation_abs_std_pixel_y)

        if self.translation_abs_mean_pixel_z is not None and not isinstance(self.translation_abs_mean_pixel_z, float):
            self.translation_abs_mean_pixel_z = float(self.translation_abs_mean_pixel_z)

        if self.translation_abs_median_pixel_z is not None and not isinstance(self.translation_abs_median_pixel_z, float):
            self.translation_abs_median_pixel_z = float(self.translation_abs_median_pixel_z)

        if self.translation_abs_std_pixel_z is not None and not isinstance(self.translation_abs_std_pixel_z, float):
            self.translation_abs_std_pixel_z = float(self.translation_abs_std_pixel_z)

        if self.translation_abs_mean_micron_x is not None and not isinstance(self.translation_abs_mean_micron_x, float):
            self.translation_abs_mean_micron_x = float(self.translation_abs_mean_micron_x)

        if self.translation_abs_median_micron_x is not None and not isinstance(self.translation_abs_median_micron_x, float):
            self.translation_abs_median_micron_x = float(self.translation_abs_median_micron_x)

        if self.translation_abs_std_micron_x is not None and not isinstance(self.translation_abs_std_micron_x, float):
            self.translation_abs_std_micron_x = float(self.translation_abs_std_micron_x)

        if self.translation_abs_mean_micron_y is not None and not isinstance(self.translation_abs_mean_micron_y, float):
            self.translation_abs_mean_micron_y = float(self.translation_abs_mean_micron_y)

        if self.translation_abs_median_micron_y is not None and not isinstance(self.translation_abs_median_micron_y, float):
            self.translation_abs_median_micron_y = float(self.translation_abs_median_micron_y)

        if self.translation_abs_std_micron_y is not None and not isinstance(self.translation_abs_std_micron_y, float):
            self.translation_abs_std_micron_y = float(self.translation_abs_std_micron_y)

        if self.translation_abs_mean_micron_z is not None and not isinstance(self.translation_abs_mean_micron_z, float):
            self.translation_abs_mean_micron_z = float(self.translation_abs_mean_micron_z)

        if self.translation_abs_median_micron_z is not None and not isinstance(self.translation_abs_median_micron_z, float):
            self.translation_abs_median_micron_z = float(self.translation_abs_median_micron_z)

        if self.translation_abs_std_micron_z is not None and not isinstance(self.translation_abs_std_micron_z, float):
            self.translation_abs_std_micron_z = float(self.translation_abs_std_micron_z)

        if self.distance_mean_micron_3d is not None and not isinstance(self.distance_mean_micron_3d, float):
            self.distance_mean_micron_3d = float(self.distance_mean_micron_3d)

        if self.distance_median_micron_3d is not None and not isinstance(self.distance_median_micron_3d, float):
            self.distance_median_micron_3d = float(self.distance_median_micron_3d)

        if self.distance_std_micron_3d is not None and not isinstance(self.distance_std_micron_3d, float):
            self.distance_std_micron_3d = float(self.distance_std_micron_3d)

        if self.rotation_z_mean is not None and not isinstance(self.rotation_z_mean, float):
            self.rotation_z_mean = float(self.rotation_z_mean)

        if self.channel_name is not None and not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self.channel_nr is not None and not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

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

    microscope: Union[dict, Microscope] = None
    input_data: Union[dict, "LightSourcePowerInputData"] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, "LightSourcePowerInputParameters"]] = None
    output: Optional[Union[dict, "LightSourcePowerOutput"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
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
class LightSourcePowerInputData(MetricsInputData):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSourcePowerInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSourcePowerInputData"
    class_name: ClassVar[str] = "LightSourcePowerInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSourcePowerInputData

    power_measurements: Union[Union[dict, "PowerMeasurement"], list[Union[dict, "PowerMeasurement"]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.power_measurements):
            self.MissingRequiredField("power_measurements")
        if not isinstance(self.power_measurements, list):
            self.power_measurements = [self.power_measurements] if self.power_measurements is not None else []
        self.power_measurements = [v if isinstance(v, PowerMeasurement) else PowerMeasurement(**as_dict(v)) for v in self.power_measurements]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LightSourcePowerInputParameters(MetricsInputParameters):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSourcePowerOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSourcePowerOutput"
    class_name: ClassVar[str] = "LightSourcePowerOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSourcePowerOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    key_measurements: Union[Union[dict, "LightSourcePowerKeyMeasurement"], list[Union[dict, "LightSourcePowerKeyMeasurement"]]] = None
    validated: Union[bool, Bool] = False

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.key_measurements):
            self.MissingRequiredField("key_measurements")
        self._normalize_inlined_as_list(slot_name="key_measurements", slot_type=LightSourcePowerKeyMeasurement, key_name="measurement_device", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LightSourcePowerKeyMeasurement(MeasurementsSeries):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSourcePowerKeyMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSourcePowerKeyMeasurement"
    class_name: ClassVar[str] = "LightSourcePowerKeyMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSourcePowerKeyMeasurement

    measurement_device: str = None
    measured_device: str = None
    measuring_location: Optional[Union[str, "MeasuringLocationEnum"]] = None
    nr_of_measurements: Optional[int] = None
    power_mean_mw: Optional[float] = None
    power_median_mw: Optional[float] = None
    power_std_mw: Optional[float] = None
    power_min_mw: Optional[float] = None
    power_max_mw: Optional[float] = None
    power_linearity_start_datetime: Optional[Union[str, XSDDateTime]] = None
    power_linearity_end_datetime: Optional[Union[str, XSDDateTime]] = None
    power_linearity_slope: Optional[float] = None
    power_linearity_intercept: Optional[float] = None
    power_linearity_coefficient_of_determination: Optional[float] = None
    power_linearity_p_value: Optional[float] = None
    power_linearity_std_err: Optional[float] = None
    short_term_power_stability_start_datetime: Optional[Union[str, XSDDateTime]] = None
    short_term_power_stability_end_datetime: Optional[Union[str, XSDDateTime]] = None
    short_term_power_stability: Optional[float] = None
    long_term_power_stability_start_datetime: Optional[Union[str, XSDDateTime]] = None
    long_term_power_stability_end_datetime: Optional[Union[str, XSDDateTime]] = None
    long_term_power_stability: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.measurement_device):
            self.MissingRequiredField("measurement_device")
        if not isinstance(self.measurement_device, str):
            self.measurement_device = str(self.measurement_device)

        if self._is_empty(self.measured_device):
            self.MissingRequiredField("measured_device")
        if not isinstance(self.measured_device, str):
            self.measured_device = str(self.measured_device)

        if self.measuring_location is not None and not isinstance(self.measuring_location, MeasuringLocationEnum):
            self.measuring_location = MeasuringLocationEnum(self.measuring_location)

        if self.nr_of_measurements is not None and not isinstance(self.nr_of_measurements, int):
            self.nr_of_measurements = int(self.nr_of_measurements)

        if self.power_mean_mw is not None and not isinstance(self.power_mean_mw, float):
            self.power_mean_mw = float(self.power_mean_mw)

        if self.power_median_mw is not None and not isinstance(self.power_median_mw, float):
            self.power_median_mw = float(self.power_median_mw)

        if self.power_std_mw is not None and not isinstance(self.power_std_mw, float):
            self.power_std_mw = float(self.power_std_mw)

        if self.power_min_mw is not None and not isinstance(self.power_min_mw, float):
            self.power_min_mw = float(self.power_min_mw)

        if self.power_max_mw is not None and not isinstance(self.power_max_mw, float):
            self.power_max_mw = float(self.power_max_mw)

        if self.power_linearity_start_datetime is not None and not isinstance(self.power_linearity_start_datetime, XSDDateTime):
            self.power_linearity_start_datetime = XSDDateTime(self.power_linearity_start_datetime)

        if self.power_linearity_end_datetime is not None and not isinstance(self.power_linearity_end_datetime, XSDDateTime):
            self.power_linearity_end_datetime = XSDDateTime(self.power_linearity_end_datetime)

        if self.power_linearity_slope is not None and not isinstance(self.power_linearity_slope, float):
            self.power_linearity_slope = float(self.power_linearity_slope)

        if self.power_linearity_intercept is not None and not isinstance(self.power_linearity_intercept, float):
            self.power_linearity_intercept = float(self.power_linearity_intercept)

        if self.power_linearity_coefficient_of_determination is not None and not isinstance(self.power_linearity_coefficient_of_determination, float):
            self.power_linearity_coefficient_of_determination = float(self.power_linearity_coefficient_of_determination)

        if self.power_linearity_p_value is not None and not isinstance(self.power_linearity_p_value, float):
            self.power_linearity_p_value = float(self.power_linearity_p_value)

        if self.power_linearity_std_err is not None and not isinstance(self.power_linearity_std_err, float):
            self.power_linearity_std_err = float(self.power_linearity_std_err)

        if self.short_term_power_stability_start_datetime is not None and not isinstance(self.short_term_power_stability_start_datetime, XSDDateTime):
            self.short_term_power_stability_start_datetime = XSDDateTime(self.short_term_power_stability_start_datetime)

        if self.short_term_power_stability_end_datetime is not None and not isinstance(self.short_term_power_stability_end_datetime, XSDDateTime):
            self.short_term_power_stability_end_datetime = XSDDateTime(self.short_term_power_stability_end_datetime)

        if self.short_term_power_stability is not None and not isinstance(self.short_term_power_stability, float):
            self.short_term_power_stability = float(self.short_term_power_stability)

        if self.long_term_power_stability_start_datetime is not None and not isinstance(self.long_term_power_stability_start_datetime, XSDDateTime):
            self.long_term_power_stability_start_datetime = XSDDateTime(self.long_term_power_stability_start_datetime)

        if self.long_term_power_stability_end_datetime is not None and not isinstance(self.long_term_power_stability_end_datetime, XSDDateTime):
            self.long_term_power_stability_end_datetime = XSDDateTime(self.long_term_power_stability_end_datetime)

        if self.long_term_power_stability is not None and not isinstance(self.long_term_power_stability, float):
            self.long_term_power_stability = float(self.long_term_power_stability)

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

    acquisition_datetime: Optional[Union[str, XSDDateTime]] = None
    light_source: Optional[Union[dict, "LightSource"]] = None
    power_meter: Optional[Union[dict, "PowerMeter"]] = None
    measuring_location: Optional[Union[str, "MeasuringLocationEnum"]] = None
    power_set_point: Optional[float] = None
    power_mw: Optional[float] = None
    integration_time_seconds: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.acquisition_datetime is not None and not isinstance(self.acquisition_datetime, XSDDateTime):
            self.acquisition_datetime = XSDDateTime(self.acquisition_datetime)

        if self.light_source is not None and not isinstance(self.light_source, LightSource):
            self.light_source = LightSource(**as_dict(self.light_source))

        if self.power_meter is not None and not isinstance(self.power_meter, PowerMeter):
            self.power_meter = PowerMeter(**as_dict(self.power_meter))

        if self.measuring_location is not None and not isinstance(self.measuring_location, MeasuringLocationEnum):
            self.measuring_location = MeasuringLocationEnum(self.measuring_location)

        if self.power_set_point is not None and not isinstance(self.power_set_point, float):
            self.power_set_point = float(self.power_set_point)

        if self.power_mw is not None and not isinstance(self.power_mw, float):
            self.power_mw = float(self.power_mw)

        if self.integration_time_seconds is not None and not isinstance(self.integration_time_seconds, float):
            self.integration_time_seconds = float(self.integration_time_seconds)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LightSource(NamedObject):
    """
    A light source.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/LightSource"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/LightSource"
    class_name: ClassVar[str] = "LightSource"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.LightSource

    name: str = None
    wavelength_nm: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self.wavelength_nm is not None and not isinstance(self.wavelength_nm, float):
            self.wavelength_nm = float(self.wavelength_nm)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PowerMeter(NamedObject):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/light_source_power/PowerMeter"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/light_source_power/PowerMeter"
    class_name: ClassVar[str] = "PowerMeter"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.PowerMeter

    name: str = None
    manufacturer: Optional[str] = None
    model: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        if self.model is not None and not isinstance(self.model, str):
            self.model = str(self.model)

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

    microscope: Union[dict, Microscope] = None
    input_data: Union[dict, "StageDriftInputData"] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, "StageDriftInputParameters"]] = None
    output: Optional[Union[dict, "StageDriftOutput"]] = None
    sample: Optional[Union[dict, "NonPSFBeads"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, StageDriftInputData):
            self.input_data = StageDriftInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, StageDriftInputParameters):
            self.input_parameters = StageDriftInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, StageDriftOutput):
            self.output = StageDriftOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, NonPSFBeads):
            self.sample = NonPSFBeads(**as_dict(self.sample))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StageDriftInputData(MetricsInputData):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StageDriftInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StageDriftInputData"
    class_name: ClassVar[str] = "StageDriftInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StageDriftInputData

    beads_images: Union[Union[dict, Image], list[Union[dict, Image]]] = None
    analysis_rois: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.beads_images):
            self.MissingRequiredField("beads_images")
        self._normalize_inlined_as_list(slot_name="beads_images", slot_type=Image, key_name="shape_x", keyed=False)

        if not isinstance(self.analysis_rois, list):
            self.analysis_rois = [self.analysis_rois] if self.analysis_rois is not None else []
        self.analysis_rois = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.analysis_rois]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StageDriftInputParameters(MetricsInputParameters):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StageDriftInputParameters"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StageDriftInputParameters"
    class_name: ClassVar[str] = "StageDriftInputParameters"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StageDriftInputParameters

    reference_frame_nr: int = 0
    snr_threshold: float = 10.0
    channel_nr: Optional[int] = 0
    bit_depth: Optional[int] = None
    saturation_threshold: Optional[float] = 0.01

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.reference_frame_nr):
            self.MissingRequiredField("reference_frame_nr")
        if not isinstance(self.reference_frame_nr, int):
            self.reference_frame_nr = int(self.reference_frame_nr)

        if self._is_empty(self.snr_threshold):
            self.MissingRequiredField("snr_threshold")
        if not isinstance(self.snr_threshold, float):
            self.snr_threshold = float(self.snr_threshold)

        if self.channel_nr is not None and not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.bit_depth is not None and not isinstance(self.bit_depth, int):
            self.bit_depth = int(self.bit_depth)

        if self.saturation_threshold is not None and not isinstance(self.saturation_threshold, float):
            self.saturation_threshold = float(self.saturation_threshold)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StageDriftOutput(MetricsOutput):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StageDriftOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StageDriftOutput"
    class_name: ClassVar[str] = "StageDriftOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StageDriftOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    key_measurements: Union[Union[dict, "StageDriftKeyMeasurement"], list[Union[dict, "StageDriftKeyMeasurement"]]] = None
    validated: Union[bool, Bool] = False
    image_properties: Optional[Union[dict, Table]] = None
    mean_square_displacements: Optional[Union[dict, Table]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.key_measurements):
            self.MissingRequiredField("key_measurements")
        if not isinstance(self.key_measurements, list):
            self.key_measurements = [self.key_measurements] if self.key_measurements is not None else []
        self.key_measurements = [v if isinstance(v, StageDriftKeyMeasurement) else StageDriftKeyMeasurement(**as_dict(v)) for v in self.key_measurements]

        if self.image_properties is not None and not isinstance(self.image_properties, Table):
            self.image_properties = Table(**as_dict(self.image_properties))

        if self.mean_square_displacements is not None and not isinstance(self.mean_square_displacements, Table):
            self.mean_square_displacements = Table(**as_dict(self.mean_square_displacements))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StageDriftKeyMeasurement(MeasurementsSeries):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/stage_drift/StageDriftKeyMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/stage_drift/StageDriftKeyMeasurement"
    class_name: ClassVar[str] = "StageDriftKeyMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.StageDriftKeyMeasurement

    stabilization_timepoint_x: Optional[int] = None
    stabilization_timepoint_y: Optional[int] = None
    stabilization_timepoint_z: Optional[int] = None
    stabilization_timepoint_3d: Optional[int] = None
    relative_position_pixel_x_mean: Optional[float] = None
    relative_position_pixel_x_median: Optional[float] = None
    relative_position_pixel_x_std: Optional[float] = None
    relative_position_pixel_y_mean: Optional[float] = None
    relative_position_pixel_y_median: Optional[float] = None
    relative_position_pixel_y_std: Optional[float] = None
    relative_position_pixel_z_mean: Optional[float] = None
    relative_position_pixel_z_median: Optional[float] = None
    relative_position_pixel_z_std: Optional[float] = None
    relative_position_micron_x_mean: Optional[float] = None
    relative_position_micron_x_median: Optional[float] = None
    relative_position_micron_x_std: Optional[float] = None
    relative_position_micron_y_mean: Optional[float] = None
    relative_position_micron_y_median: Optional[float] = None
    relative_position_micron_y_std: Optional[float] = None
    relative_position_micron_z_mean: Optional[float] = None
    relative_position_micron_z_median: Optional[float] = None
    relative_position_micron_z_std: Optional[float] = None
    displacement_pixel_x_mean: Optional[float] = None
    displacement_pixel_x_median: Optional[float] = None
    displacement_pixel_x_std: Optional[float] = None
    displacement_pixel_y_mean: Optional[float] = None
    displacement_pixel_y_median: Optional[float] = None
    displacement_pixel_y_std: Optional[float] = None
    displacement_pixel_z_mean: Optional[float] = None
    displacement_pixel_z_median: Optional[float] = None
    displacement_pixel_z_std: Optional[float] = None
    displacement_micron_x_mean: Optional[float] = None
    displacement_micron_x_median: Optional[float] = None
    displacement_micron_x_std: Optional[float] = None
    displacement_micron_y_mean: Optional[float] = None
    displacement_micron_y_median: Optional[float] = None
    displacement_micron_y_std: Optional[float] = None
    displacement_micron_z_mean: Optional[float] = None
    displacement_micron_z_median: Optional[float] = None
    displacement_micron_z_std: Optional[float] = None
    displacement_micron_3d_mean: Optional[float] = None
    displacement_micron_3d_median: Optional[float] = None
    displacement_micron_3d_std: Optional[float] = None
    velocity_micron_per_sec_x_mean: Optional[float] = None
    velocity_micron_per_sec_x_median: Optional[float] = None
    velocity_micron_per_sec_x_std: Optional[float] = None
    velocity_micron_per_sec_y_mean: Optional[float] = None
    velocity_micron_per_sec_y_median: Optional[float] = None
    velocity_micron_per_sec_y_std: Optional[float] = None
    velocity_micron_per_sec_z_mean: Optional[float] = None
    velocity_micron_per_sec_z_median: Optional[float] = None
    velocity_micron_per_sec_z_std: Optional[float] = None
    velocity_micron_per_sec_3d_mean: Optional[float] = None
    velocity_micron_per_sec_3d_median: Optional[float] = None
    velocity_micron_per_sec_3d_std: Optional[float] = None
    msd_slope_pixel_x: Optional[float] = None
    msd_slope_pixel_y: Optional[float] = None
    msd_slope_pixel_z: Optional[float] = None
    msd_slope_micron_x: Optional[float] = None
    msd_slope_micron_y: Optional[float] = None
    msd_slope_micron_z: Optional[float] = None
    msd_slope_micron_3d: Optional[float] = None
    msd_intercept_pixel_x: Optional[float] = None
    msd_intercept_pixel_y: Optional[float] = None
    msd_intercept_pixel_z: Optional[float] = None
    msd_intercept_micron_x: Optional[float] = None
    msd_intercept_micron_y: Optional[float] = None
    msd_intercept_micron_z: Optional[float] = None
    msd_intercept_micron_3d: Optional[float] = None
    msd_r2_x: Optional[float] = None
    msd_r2_y: Optional[float] = None
    msd_r2_z: Optional[float] = None
    msd_r2_3d: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.stabilization_timepoint_x is not None and not isinstance(self.stabilization_timepoint_x, int):
            self.stabilization_timepoint_x = int(self.stabilization_timepoint_x)

        if self.stabilization_timepoint_y is not None and not isinstance(self.stabilization_timepoint_y, int):
            self.stabilization_timepoint_y = int(self.stabilization_timepoint_y)

        if self.stabilization_timepoint_z is not None and not isinstance(self.stabilization_timepoint_z, int):
            self.stabilization_timepoint_z = int(self.stabilization_timepoint_z)

        if self.stabilization_timepoint_3d is not None and not isinstance(self.stabilization_timepoint_3d, int):
            self.stabilization_timepoint_3d = int(self.stabilization_timepoint_3d)

        if self.relative_position_pixel_x_mean is not None and not isinstance(self.relative_position_pixel_x_mean, float):
            self.relative_position_pixel_x_mean = float(self.relative_position_pixel_x_mean)

        if self.relative_position_pixel_x_median is not None and not isinstance(self.relative_position_pixel_x_median, float):
            self.relative_position_pixel_x_median = float(self.relative_position_pixel_x_median)

        if self.relative_position_pixel_x_std is not None and not isinstance(self.relative_position_pixel_x_std, float):
            self.relative_position_pixel_x_std = float(self.relative_position_pixel_x_std)

        if self.relative_position_pixel_y_mean is not None and not isinstance(self.relative_position_pixel_y_mean, float):
            self.relative_position_pixel_y_mean = float(self.relative_position_pixel_y_mean)

        if self.relative_position_pixel_y_median is not None and not isinstance(self.relative_position_pixel_y_median, float):
            self.relative_position_pixel_y_median = float(self.relative_position_pixel_y_median)

        if self.relative_position_pixel_y_std is not None and not isinstance(self.relative_position_pixel_y_std, float):
            self.relative_position_pixel_y_std = float(self.relative_position_pixel_y_std)

        if self.relative_position_pixel_z_mean is not None and not isinstance(self.relative_position_pixel_z_mean, float):
            self.relative_position_pixel_z_mean = float(self.relative_position_pixel_z_mean)

        if self.relative_position_pixel_z_median is not None and not isinstance(self.relative_position_pixel_z_median, float):
            self.relative_position_pixel_z_median = float(self.relative_position_pixel_z_median)

        if self.relative_position_pixel_z_std is not None and not isinstance(self.relative_position_pixel_z_std, float):
            self.relative_position_pixel_z_std = float(self.relative_position_pixel_z_std)

        if self.relative_position_micron_x_mean is not None and not isinstance(self.relative_position_micron_x_mean, float):
            self.relative_position_micron_x_mean = float(self.relative_position_micron_x_mean)

        if self.relative_position_micron_x_median is not None and not isinstance(self.relative_position_micron_x_median, float):
            self.relative_position_micron_x_median = float(self.relative_position_micron_x_median)

        if self.relative_position_micron_x_std is not None and not isinstance(self.relative_position_micron_x_std, float):
            self.relative_position_micron_x_std = float(self.relative_position_micron_x_std)

        if self.relative_position_micron_y_mean is not None and not isinstance(self.relative_position_micron_y_mean, float):
            self.relative_position_micron_y_mean = float(self.relative_position_micron_y_mean)

        if self.relative_position_micron_y_median is not None and not isinstance(self.relative_position_micron_y_median, float):
            self.relative_position_micron_y_median = float(self.relative_position_micron_y_median)

        if self.relative_position_micron_y_std is not None and not isinstance(self.relative_position_micron_y_std, float):
            self.relative_position_micron_y_std = float(self.relative_position_micron_y_std)

        if self.relative_position_micron_z_mean is not None and not isinstance(self.relative_position_micron_z_mean, float):
            self.relative_position_micron_z_mean = float(self.relative_position_micron_z_mean)

        if self.relative_position_micron_z_median is not None and not isinstance(self.relative_position_micron_z_median, float):
            self.relative_position_micron_z_median = float(self.relative_position_micron_z_median)

        if self.relative_position_micron_z_std is not None and not isinstance(self.relative_position_micron_z_std, float):
            self.relative_position_micron_z_std = float(self.relative_position_micron_z_std)

        if self.displacement_pixel_x_mean is not None and not isinstance(self.displacement_pixel_x_mean, float):
            self.displacement_pixel_x_mean = float(self.displacement_pixel_x_mean)

        if self.displacement_pixel_x_median is not None and not isinstance(self.displacement_pixel_x_median, float):
            self.displacement_pixel_x_median = float(self.displacement_pixel_x_median)

        if self.displacement_pixel_x_std is not None and not isinstance(self.displacement_pixel_x_std, float):
            self.displacement_pixel_x_std = float(self.displacement_pixel_x_std)

        if self.displacement_pixel_y_mean is not None and not isinstance(self.displacement_pixel_y_mean, float):
            self.displacement_pixel_y_mean = float(self.displacement_pixel_y_mean)

        if self.displacement_pixel_y_median is not None and not isinstance(self.displacement_pixel_y_median, float):
            self.displacement_pixel_y_median = float(self.displacement_pixel_y_median)

        if self.displacement_pixel_y_std is not None and not isinstance(self.displacement_pixel_y_std, float):
            self.displacement_pixel_y_std = float(self.displacement_pixel_y_std)

        if self.displacement_pixel_z_mean is not None and not isinstance(self.displacement_pixel_z_mean, float):
            self.displacement_pixel_z_mean = float(self.displacement_pixel_z_mean)

        if self.displacement_pixel_z_median is not None and not isinstance(self.displacement_pixel_z_median, float):
            self.displacement_pixel_z_median = float(self.displacement_pixel_z_median)

        if self.displacement_pixel_z_std is not None and not isinstance(self.displacement_pixel_z_std, float):
            self.displacement_pixel_z_std = float(self.displacement_pixel_z_std)

        if self.displacement_micron_x_mean is not None and not isinstance(self.displacement_micron_x_mean, float):
            self.displacement_micron_x_mean = float(self.displacement_micron_x_mean)

        if self.displacement_micron_x_median is not None and not isinstance(self.displacement_micron_x_median, float):
            self.displacement_micron_x_median = float(self.displacement_micron_x_median)

        if self.displacement_micron_x_std is not None and not isinstance(self.displacement_micron_x_std, float):
            self.displacement_micron_x_std = float(self.displacement_micron_x_std)

        if self.displacement_micron_y_mean is not None and not isinstance(self.displacement_micron_y_mean, float):
            self.displacement_micron_y_mean = float(self.displacement_micron_y_mean)

        if self.displacement_micron_y_median is not None and not isinstance(self.displacement_micron_y_median, float):
            self.displacement_micron_y_median = float(self.displacement_micron_y_median)

        if self.displacement_micron_y_std is not None and not isinstance(self.displacement_micron_y_std, float):
            self.displacement_micron_y_std = float(self.displacement_micron_y_std)

        if self.displacement_micron_z_mean is not None and not isinstance(self.displacement_micron_z_mean, float):
            self.displacement_micron_z_mean = float(self.displacement_micron_z_mean)

        if self.displacement_micron_z_median is not None and not isinstance(self.displacement_micron_z_median, float):
            self.displacement_micron_z_median = float(self.displacement_micron_z_median)

        if self.displacement_micron_z_std is not None and not isinstance(self.displacement_micron_z_std, float):
            self.displacement_micron_z_std = float(self.displacement_micron_z_std)

        if self.displacement_micron_3d_mean is not None and not isinstance(self.displacement_micron_3d_mean, float):
            self.displacement_micron_3d_mean = float(self.displacement_micron_3d_mean)

        if self.displacement_micron_3d_median is not None and not isinstance(self.displacement_micron_3d_median, float):
            self.displacement_micron_3d_median = float(self.displacement_micron_3d_median)

        if self.displacement_micron_3d_std is not None and not isinstance(self.displacement_micron_3d_std, float):
            self.displacement_micron_3d_std = float(self.displacement_micron_3d_std)

        if self.velocity_micron_per_sec_x_mean is not None and not isinstance(self.velocity_micron_per_sec_x_mean, float):
            self.velocity_micron_per_sec_x_mean = float(self.velocity_micron_per_sec_x_mean)

        if self.velocity_micron_per_sec_x_median is not None and not isinstance(self.velocity_micron_per_sec_x_median, float):
            self.velocity_micron_per_sec_x_median = float(self.velocity_micron_per_sec_x_median)

        if self.velocity_micron_per_sec_x_std is not None and not isinstance(self.velocity_micron_per_sec_x_std, float):
            self.velocity_micron_per_sec_x_std = float(self.velocity_micron_per_sec_x_std)

        if self.velocity_micron_per_sec_y_mean is not None and not isinstance(self.velocity_micron_per_sec_y_mean, float):
            self.velocity_micron_per_sec_y_mean = float(self.velocity_micron_per_sec_y_mean)

        if self.velocity_micron_per_sec_y_median is not None and not isinstance(self.velocity_micron_per_sec_y_median, float):
            self.velocity_micron_per_sec_y_median = float(self.velocity_micron_per_sec_y_median)

        if self.velocity_micron_per_sec_y_std is not None and not isinstance(self.velocity_micron_per_sec_y_std, float):
            self.velocity_micron_per_sec_y_std = float(self.velocity_micron_per_sec_y_std)

        if self.velocity_micron_per_sec_z_mean is not None and not isinstance(self.velocity_micron_per_sec_z_mean, float):
            self.velocity_micron_per_sec_z_mean = float(self.velocity_micron_per_sec_z_mean)

        if self.velocity_micron_per_sec_z_median is not None and not isinstance(self.velocity_micron_per_sec_z_median, float):
            self.velocity_micron_per_sec_z_median = float(self.velocity_micron_per_sec_z_median)

        if self.velocity_micron_per_sec_z_std is not None and not isinstance(self.velocity_micron_per_sec_z_std, float):
            self.velocity_micron_per_sec_z_std = float(self.velocity_micron_per_sec_z_std)

        if self.velocity_micron_per_sec_3d_mean is not None and not isinstance(self.velocity_micron_per_sec_3d_mean, float):
            self.velocity_micron_per_sec_3d_mean = float(self.velocity_micron_per_sec_3d_mean)

        if self.velocity_micron_per_sec_3d_median is not None and not isinstance(self.velocity_micron_per_sec_3d_median, float):
            self.velocity_micron_per_sec_3d_median = float(self.velocity_micron_per_sec_3d_median)

        if self.velocity_micron_per_sec_3d_std is not None and not isinstance(self.velocity_micron_per_sec_3d_std, float):
            self.velocity_micron_per_sec_3d_std = float(self.velocity_micron_per_sec_3d_std)

        if self.msd_slope_pixel_x is not None and not isinstance(self.msd_slope_pixel_x, float):
            self.msd_slope_pixel_x = float(self.msd_slope_pixel_x)

        if self.msd_slope_pixel_y is not None and not isinstance(self.msd_slope_pixel_y, float):
            self.msd_slope_pixel_y = float(self.msd_slope_pixel_y)

        if self.msd_slope_pixel_z is not None and not isinstance(self.msd_slope_pixel_z, float):
            self.msd_slope_pixel_z = float(self.msd_slope_pixel_z)

        if self.msd_slope_micron_x is not None and not isinstance(self.msd_slope_micron_x, float):
            self.msd_slope_micron_x = float(self.msd_slope_micron_x)

        if self.msd_slope_micron_y is not None and not isinstance(self.msd_slope_micron_y, float):
            self.msd_slope_micron_y = float(self.msd_slope_micron_y)

        if self.msd_slope_micron_z is not None and not isinstance(self.msd_slope_micron_z, float):
            self.msd_slope_micron_z = float(self.msd_slope_micron_z)

        if self.msd_slope_micron_3d is not None and not isinstance(self.msd_slope_micron_3d, float):
            self.msd_slope_micron_3d = float(self.msd_slope_micron_3d)

        if self.msd_intercept_pixel_x is not None and not isinstance(self.msd_intercept_pixel_x, float):
            self.msd_intercept_pixel_x = float(self.msd_intercept_pixel_x)

        if self.msd_intercept_pixel_y is not None and not isinstance(self.msd_intercept_pixel_y, float):
            self.msd_intercept_pixel_y = float(self.msd_intercept_pixel_y)

        if self.msd_intercept_pixel_z is not None and not isinstance(self.msd_intercept_pixel_z, float):
            self.msd_intercept_pixel_z = float(self.msd_intercept_pixel_z)

        if self.msd_intercept_micron_x is not None and not isinstance(self.msd_intercept_micron_x, float):
            self.msd_intercept_micron_x = float(self.msd_intercept_micron_x)

        if self.msd_intercept_micron_y is not None and not isinstance(self.msd_intercept_micron_y, float):
            self.msd_intercept_micron_y = float(self.msd_intercept_micron_y)

        if self.msd_intercept_micron_z is not None and not isinstance(self.msd_intercept_micron_z, float):
            self.msd_intercept_micron_z = float(self.msd_intercept_micron_z)

        if self.msd_intercept_micron_3d is not None and not isinstance(self.msd_intercept_micron_3d, float):
            self.msd_intercept_micron_3d = float(self.msd_intercept_micron_3d)

        if self.msd_r2_x is not None and not isinstance(self.msd_r2_x, float):
            self.msd_r2_x = float(self.msd_r2_x)

        if self.msd_r2_y is not None and not isinstance(self.msd_r2_y, float):
            self.msd_r2_y = float(self.msd_r2_y)

        if self.msd_r2_z is not None and not isinstance(self.msd_r2_z, float):
            self.msd_r2_z = float(self.msd_r2_z)

        if self.msd_r2_3d is not None and not isinstance(self.msd_r2_3d, float):
            self.msd_r2_3d = float(self.msd_r2_3d)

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

    microscope: Union[dict, Microscope] = None
    input_data: Union[dict, "UserExperimentInputData"] = None
    processed: Union[bool, Bool] = False
    input_parameters: Optional[Union[dict, "UserExperimentInputParameters"]] = None
    output: Optional[Union[dict, "UserExperimentOutput"]] = None
    sample: Optional[Union[dict, "UserExperiment"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.input_data):
            self.MissingRequiredField("input_data")
        if not isinstance(self.input_data, UserExperimentInputData):
            self.input_data = UserExperimentInputData(**as_dict(self.input_data))

        if self.input_parameters is not None and not isinstance(self.input_parameters, UserExperimentInputParameters):
            self.input_parameters = UserExperimentInputParameters(**as_dict(self.input_parameters))

        if self.output is not None and not isinstance(self.output, UserExperimentOutput):
            self.output = UserExperimentOutput(**as_dict(self.output))

        if self.sample is not None and not isinstance(self.sample, UserExperiment):
            self.sample = UserExperiment(**as_dict(self.sample))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserExperimentInputData(MetricsInputData):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/UserExperimentInputData"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/UserExperimentInputData"
    class_name: ClassVar[str] = "UserExperimentInputData"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.UserExperimentInputData

    user_experiment_images: Union[Union[dict, Image], list[Union[dict, Image]]] = None
    orthogonal_rois: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()
    profile_rois: Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.user_experiment_images):
            self.MissingRequiredField("user_experiment_images")
        self._normalize_inlined_as_list(slot_name="user_experiment_images", slot_type=Image, key_name="shape_x", keyed=False)

        if not isinstance(self.orthogonal_rois, list):
            self.orthogonal_rois = [self.orthogonal_rois] if self.orthogonal_rois is not None else []
        self.orthogonal_rois = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.orthogonal_rois]

        if not isinstance(self.profile_rois, list):
            self.profile_rois = [self.profile_rois] if self.profile_rois is not None else []
        self.profile_rois = [v if isinstance(v, Roi) else Roi(**as_dict(v)) for v in self.profile_rois]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserExperimentInputParameters(MetricsInputParameters):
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
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/UserExperimentOutput"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/UserExperimentOutput"
    class_name: ClassVar[str] = "UserExperimentOutput"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.UserExperimentOutput

    processing_application: Union[str, list[str]] = None
    processing_version: Union[str, list[str]] = None
    processing_datetime: Union[str, XSDDateTime] = None
    key_measurements: Union[Union[dict, "UserExperimentKeyMeasurement"], list[Union[dict, "UserExperimentKeyMeasurement"]]] = None
    validated: Union[bool, Bool] = False
    intensity_profiles: Optional[Union[Union[dict, Table], list[Union[dict, Table]]]] = empty_list()
    orthogonal_images: Optional[Union[Union[dict, OrthogonalImage], list[Union[dict, OrthogonalImage]]]] = empty_list()
    fft_images: Optional[Union[Union[dict, Image], list[Union[dict, Image]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.key_measurements):
            self.MissingRequiredField("key_measurements")
        if not isinstance(self.key_measurements, list):
            self.key_measurements = [self.key_measurements] if self.key_measurements is not None else []
        self.key_measurements = [v if isinstance(v, UserExperimentKeyMeasurement) else UserExperimentKeyMeasurement(**as_dict(v)) for v in self.key_measurements]

        if not isinstance(self.intensity_profiles, list):
            self.intensity_profiles = [self.intensity_profiles] if self.intensity_profiles is not None else []
        self.intensity_profiles = [v if isinstance(v, Table) else Table(**as_dict(v)) for v in self.intensity_profiles]

        self._normalize_inlined_as_list(slot_name="orthogonal_images", slot_type=OrthogonalImage, key_name="shape_x", keyed=False)

        self._normalize_inlined_as_list(slot_name="fft_images", slot_type=Image, key_name="shape_x", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserExperimentKeyMeasurement(MeasurementsSeries):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA["analyses/user_experiment/UserExperimentKeyMeasurement"]
    class_class_curie: ClassVar[str] = "microscopemetrics_schema:analyses/user_experiment/UserExperimentKeyMeasurement"
    class_name: ClassVar[str] = "UserExperimentKeyMeasurement"
    class_model_uri: ClassVar[URIRef] = MICROSCOPEMETRICS_SCHEMA.UserExperimentKeyMeasurement

    variation_coefficient: Optional[float] = None
    saturated_channels: Optional[int] = None
    channel_name: Optional[str] = None
    channel_nr: Optional[int] = None
    ex_wavelength: Optional[int] = None
    em_wavelength: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.variation_coefficient is not None and not isinstance(self.variation_coefficient, float):
            self.variation_coefficient = float(self.variation_coefficient)

        if self.saturated_channels is not None and not isinstance(self.saturated_channels, int):
            self.saturated_channels = int(self.saturated_channels)

        if self.channel_name is not None and not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self.channel_nr is not None and not isinstance(self.channel_nr, int):
            self.channel_nr = int(self.channel_nr)

        if self.ex_wavelength is not None and not isinstance(self.ex_wavelength, int):
            self.ex_wavelength = int(self.ex_wavelength)

        if self.em_wavelength is not None and not isinstance(self.em_wavelength, int):
            self.em_wavelength = int(self.em_wavelength)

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

    preparation_protocol: Union[dict, Protocol] = None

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

    preparation_protocol: Union[dict, Protocol] = None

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

    preparation_protocol: Union[dict, Protocol] = None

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

    preparation_protocol: Union[dict, Protocol] = None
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

    preparation_protocol: Union[dict, Protocol] = None
    bead_diameter_micron: float = None
    excitation_wavelengths_nm: Union[float, list[float]] = None
    emission_wavelengths_nm: Union[float, list[float]] = None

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

    preparation_protocol: Union[dict, Protocol] = None
    bead_diameter_micron: float = None
    excitation_wavelengths_nm: Union[float, list[float]] = None
    emission_wavelengths_nm: Union[float, list[float]] = None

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

    preparation_protocol: Union[dict, Protocol] = None
    bead_diameter_micron: float = None
    excitation_wavelengths_nm: Union[float, list[float]] = None
    emission_wavelengths_nm: Union[float, list[float]] = None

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

    preparation_protocol: Union[dict, Protocol] = None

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

    preparation_protocol: Union[dict, Protocol] = None

# Enumerations
class PlaneAxisEnum(EnumDefinitionImpl):
    """
    The axis of the plane
    """
    XY = PermissibleValue(
        text="XY",
        description="The XY plane")
    XZ = PermissibleValue(
        text="XZ",
        description="The XZ plane")
    YZ = PermissibleValue(
        text="YZ",
        description="The YZ plane")

    _defn = EnumDefinition(
        name="PlaneAxisEnum",
        description="The axis of the plane",
    )

class CommentTypesEnum(EnumDefinitionImpl):
    """
    The type of the comment
    """
    ACQUISITION = PermissibleValue(
        text="ACQUISITION",
        description="The comment is referring to the acquisition")
    PROCESSING = PermissibleValue(
        text="PROCESSING",
        description="The comment is referring to the processing")
    OTHER = PermissibleValue(
        text="OTHER",
        description="The comment is referring to something else")

    _defn = EnumDefinition(
        name="CommentTypesEnum",
        description="The type of the comment",
    )

class MicroscopeTypeEnum(EnumDefinitionImpl):
    """
    The type of the microscope
    """
    WIDEFIELD = PermissibleValue(
        text="WIDEFIELD",
        description="A wide-field microscope")
    CONFOCAL = PermissibleValue(
        text="CONFOCAL",
        description="A confocal microscope")
    STED = PermissibleValue(
        text="STED",
        description="A STED microscope")
    SIM3D = PermissibleValue(
        text="SIM3D",
        description="A 3D-SIM microscope")
    OTHER = PermissibleValue(
        text="OTHER",
        description="Another type of microscope")

    _defn = EnumDefinition(
        name="MicroscopeTypeEnum",
        description="The type of the microscope",
    )

class OMEROObjectTypeEnum(EnumDefinitionImpl):
    """
    The type of the OMERO object
    """
    IMAGE = PermissibleValue(
        text="IMAGE",
        description="An image")
    CHANNEL = PermissibleValue(
        text="CHANNEL",
        description="A channel")
    DATASET = PermissibleValue(
        text="DATASET",
        description="A dataset")
    PROJECT = PermissibleValue(
        text="PROJECT",
        description="A project")
    EXPERIMENTERGROUP = PermissibleValue(
        text="EXPERIMENTERGROUP",
        description="A group")
    EXPERIMENTER = PermissibleValue(
        text="EXPERIMENTER",
        description="An experimenter")
    TABLE = PermissibleValue(
        text="TABLE",
        description="A table")
    KEY_VALUES = PermissibleValue(
        text="KEY_VALUES",
        description="A set of key-value pairs")
    TAG = PermissibleValue(
        text="TAG",
        description="A tag")
    COMMENT = PermissibleValue(
        text="COMMENT",
        description="A comment")
    ROI = PermissibleValue(
        text="ROI",
        description="A region of interest")
    FILEANNOTATION = PermissibleValue(
        text="FILEANNOTATION",
        description="A file")

    _defn = EnumDefinition(
        name="OMEROObjectTypeEnum",
        description="The type of the OMERO object",
    )

class DomainEnum(EnumDefinitionImpl):
    """
    Enum describing the physical domain of the measurement
    """
    SPACE = PermissibleValue(
        text="SPACE",
        description="The physical space")
    TIME = PermissibleValue(
        text="TIME",
        description="The temporal domain")

    _defn = EnumDefinition(
        name="DomainEnum",
        description="Enum describing the physical domain of the measurement",
    )

class DimensionEnum(EnumDefinitionImpl):
    """
    Possible axis of measurement
    """
    X = PermissibleValue(
        text="X",
        description="The X axis")
    Y = PermissibleValue(
        text="Y",
        description="The Y axis")
    Z = PermissibleValue(
        text="Z",
        description="The Z axis")
    C = PermissibleValue(
        text="C",
        description="The C axis")
    T = PermissibleValue(
        text="T",
        description="The T axis")
    XY = PermissibleValue(
        text="XY",
        description="The XY plane")
    XZ = PermissibleValue(
        text="XZ",
        description="The XZ plane")
    YZ = PermissibleValue(
        text="YZ",
        description="The YZ plane")

    _defn = EnumDefinition(
        name="DimensionEnum",
        description="Possible axis of measurement",
    )

class AggregationMethod(EnumDefinitionImpl):
    """
    Methods for data aggregation
    """
    MEAN = PermissibleValue(
        text="MEAN",
        description="The mean value")
    MEDIAN = PermissibleValue(
        text="MEDIAN",
        description="The median value")
    MAX = PermissibleValue(
        text="MAX",
        description="The maximum value")
    MIN = PermissibleValue(
        text="MIN",
        description="The minimum value")
    STD = PermissibleValue(
        text="STD",
        description="The standard deviation of the mean")

    _defn = EnumDefinition(
        name="AggregationMethod",
        description="Methods for data aggregation",
    )

class MeasuringLocationEnum(EnumDefinitionImpl):
    """
    The location at which the measurement was taken.
    """
    SOURCE_EXIT = PermissibleValue(
        text="SOURCE_EXIT",
        description="Power at the exit of the light source")
    FIBER_EXIT = PermissibleValue(
        text="FIBER_EXIT",
        description="Power at the exit of the fiber")
    OBJECTIVE_BACKFOCAL = PermissibleValue(
        text="OBJECTIVE_BACKFOCAL",
        description="Power at the back focal plane of the objective")
    OBJECTIVE_EXIT = PermissibleValue(
        text="OBJECTIVE_EXIT",
        description="Power at the exit of the objective")
    OBJECTIVE_FOCAL = PermissibleValue(
        text="OBJECTIVE_FOCAL",
        description="Power at the focal plane of the objective")
    OTHER = PermissibleValue(
        text="OTHER",
        description="Other location")

    _defn = EnumDefinition(
        name="MeasuringLocationEnum",
        description="The location at which the measurement was taken.",
    )

# Slots
class slots:
    pass

slots.acquisition_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/acquisition_datetime'], name="acquisition_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/acquisition_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.acquisition_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.data_uri = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/data_uri'], name="data_uri", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/data_uri'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.data_uri, domain=None, range=Optional[str])

slots.omero_host = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/omero_host'], name="omero_host", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/omero_host'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.omero_host, domain=None, range=Optional[str])

slots.omero_port = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/omero_port'], name="omero_port", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/omero_port'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.omero_port, domain=None, range=Optional[int])

slots.omero_object_type = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/omero_object_type'], name="omero_object_type", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/omero_object_type'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.omero_object_type, domain=None, range=Optional[Union[str, "OMEROObjectTypeEnum"]])

slots.omero_object_id = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/omero_object_id'], name="omero_object_id", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/omero_object_id'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.omero_object_id, domain=None, range=Optional[int])

slots.microscope_type = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/microscope_type'], name="microscope_type", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/microscope_type'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.microscope_type, domain=None, range=Optional[Union[str, "MicroscopeTypeEnum"]])

slots.comments = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/comments'], name="comments", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/comments'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comments, domain=None, range=Optional[Union[Union[dict, Comment], list[Union[dict, Comment]]]])

slots.sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sample, domain=None, range=Optional[Union[dict, Sample]])

slots.input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.input_data, domain=None, range=Union[dict, MetricsInputData])

slots.input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.input_parameters, domain=None, range=Optional[Union[dict, MetricsInputParameters]])

slots.output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.output, domain=None, range=Optional[Union[dict, MetricsOutput]])

slots.key_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/key_measurements'], name="key_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/key_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.key_measurements, domain=None, range=Union[Union[dict, MeasurementsSeries], list[Union[dict, MeasurementsSeries]]])

slots.intensity_profiles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/intensity_profiles'], name="intensity_profiles", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/intensity_profiles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_profiles, domain=None, range=Optional[Union[Union[dict, Table], list[Union[dict, Table]]]])

slots.bead_properties = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/bead_properties'], name="bead_properties", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/bead_properties'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.bead_properties, domain=None, range=Optional[Union[dict, Table]])

slots.image_properties = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/image_properties'], name="image_properties", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/image_properties'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image_properties, domain=None, range=Optional[Union[dict, Table]])

slots.analyzed_bead_centers = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/analyzed_bead_centers'], name="analyzed_bead_centers", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/analyzed_bead_centers'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.analyzed_bead_centers, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.considered_bead_centers_lateral_edge = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_bead_centers_lateral_edge'], name="considered_bead_centers_lateral_edge", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_bead_centers_lateral_edge'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bead_centers_lateral_edge, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.considered_bead_centers_self_proximity = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_bead_centers_self_proximity'], name="considered_bead_centers_self_proximity", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_bead_centers_self_proximity'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bead_centers_self_proximity, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.considered_bead_centers_axial_edge = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_bead_centers_axial_edge'], name="considered_bead_centers_axial_edge", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_bead_centers_axial_edge'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bead_centers_axial_edge, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.considered_bead_centers_outlier = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_bead_centers_outlier'], name="considered_bead_centers_outlier", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_bead_centers_outlier'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bead_centers_outlier, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.total_bead_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/total_bead_count'], name="total_bead_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/total_bead_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.total_bead_count, domain=None, range=Optional[int])

slots.considered_valid_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_valid_count'], name="considered_valid_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_valid_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_valid_count, domain=None, range=Optional[int])

slots.considered_lateral_edge_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_lateral_edge_count'], name="considered_lateral_edge_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_lateral_edge_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_lateral_edge_count, domain=None, range=Optional[int])

slots.considered_self_proximity_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_self_proximity_count'], name="considered_self_proximity_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_self_proximity_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_self_proximity_count, domain=None, range=Optional[int])

slots.considered_axial_edge_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_axial_edge_count'], name="considered_axial_edge_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_axial_edge_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_axial_edge_count, domain=None, range=Optional[int])

slots.considered_outlier_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/considered_outlier_count'], name="considered_outlier_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/considered_outlier_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_outlier_count, domain=None, range=Optional[int])

slots.preparation_protocol = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/preparation_protocol'], name="preparation_protocol", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/preparation_protocol'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.preparation_protocol, domain=None, range=Union[dict, Protocol])

slots.preparation_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/preparation_datetime'], name="preparation_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/preparation_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.preparation_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.data_reference = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/data_reference'], name="data_reference", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/data_reference'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.data_reference, domain=None, range=Optional[Union[dict, DataReference]])

slots.linked_references = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/linked_references'], name="linked_references", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/linked_references'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.linked_references, domain=None, range=Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]])

slots.voxel_size_x_micron = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/voxel_size_x_micron'], name="voxel_size_x_micron", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/voxel_size_x_micron'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.voxel_size_x_micron, domain=None, range=Optional[float])

slots.voxel_size_y_micron = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/voxel_size_y_micron'], name="voxel_size_y_micron", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/voxel_size_y_micron'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.voxel_size_y_micron, domain=None, range=Optional[float])

slots.voxel_size_z_micron = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/voxel_size_z_micron'], name="voxel_size_z_micron", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/voxel_size_z_micron'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.voxel_size_z_micron, domain=None, range=Optional[float])

slots.shape_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/shape_x'], name="shape_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/shape_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape_x, domain=None, range=int)

slots.shape_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/shape_y'], name="shape_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/shape_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape_y, domain=None, range=int)

slots.shape_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/shape_z'], name="shape_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/shape_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape_z, domain=None, range=int)

slots.shape_c = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/shape_c'], name="shape_c", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/shape_c'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape_c, domain=None, range=int)

slots.shape_t = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/shape_t'], name="shape_t", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/shape_t'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape_t, domain=None, range=int)

slots.time_series = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/time_series'], name="time_series", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/time_series'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.time_series, domain=None, range=Optional[Union[dict, TimeSeries]])

slots.channel_series = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/channel_series'], name="channel_series", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/channel_series'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.channel_series, domain=None, range=Optional[Union[dict, ChannelSeries]])

slots.source_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/source_images'], name="source_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/source_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.source_images, domain=None, range=Optional[Union[Union[dict, DataReference], list[Union[dict, DataReference]]]])

slots.array_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/array_data'], name="array_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/array_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.array_data, domain=None, range=Optional[Union[dict, MetaObject]])

slots.table_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/table_data'], name="table_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/table_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.table_data, domain=None, range=Optional[Union[dict, MetaObject]])

slots.x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/x'], name="x", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.x, domain=None, range=float)

slots.y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/y'], name="y", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.y, domain=None, range=float)

slots.z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/z'], name="z", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.z, domain=None, range=Optional[float])

slots.c = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/c'], name="c", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/c'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.c, domain=None, range=Optional[int])

slots.t = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/t'], name="t", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/t'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.t, domain=None, range=Optional[int])

slots.w = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/w'], name="w", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/w'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.w, domain=None, range=float)

slots.h = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/h'], name="h", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/h'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.h, domain=None, range=float)

slots.microscope_collection = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/microscope_collection'], name="microscope_collection", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/microscope_collection'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.microscope_collection, domain=None, range=Union[Union[dict, Microscope], list[Union[dict, Microscope]]])

slots.comment = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/comment'], name="comment", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/comment'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment, domain=None, range=Optional[Union[dict, Comment]])

slots.comment_collection = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/comment_collection'], name="comment_collection", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/comment_collection'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment_collection, domain=None, range=Optional[Union[Union[dict, Comment], list[Union[dict, Comment]]]])

slots.manufacturer = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/manufacturer'], name="manufacturer", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/manufacturer'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.manufacturer, domain=None, range=Optional[str])

slots.model = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/model'], name="model", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/model'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.model, domain=None, range=Optional[str])

slots.serial_number = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/serial_number'], name="serial_number", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/serial_number'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.serial_number, domain=None, range=Optional[str])

slots.excitation_wavelength_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/excitation_wavelength_nm'], name="excitation_wavelength_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/excitation_wavelength_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.excitation_wavelength_nm, domain=None, range=Optional[float])

slots.emission_wavelength_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/emission_wavelength_nm'], name="emission_wavelength_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/emission_wavelength_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.emission_wavelength_nm, domain=None, range=Optional[float])

slots.image_name = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/image_name'], name="image_name", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/image_name'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image_name, domain=None, range=Optional[str])

slots.image_id = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/image_id'], name="image_id", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/image_id'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.image_id, domain=None, range=Optional[str])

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

slots.ex_wavelength = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/ex_wavelength'], name="ex_wavelength", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/ex_wavelength'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.ex_wavelength, domain=None, range=Optional[int])

slots.em_wavelength = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/em_wavelength'], name="em_wavelength", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/em_wavelength'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.em_wavelength, domain=None, range=Optional[int])

slots.measurement_device = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/measurement_device'], name="measurement_device", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/measurement_device'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.measurement_device, domain=None, range=str)

slots.measured_device = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/measured_device'], name="measured_device", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/measured_device'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.measured_device, domain=None, range=str)

slots.value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/value'], name="value", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.value, domain=None, range=float)

slots.error = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/error'], name="error", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/error'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.error, domain=None, range=Optional[float])

slots.domain = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/domain'], name="domain", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/domain'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.domain, domain=None, range=Optional[Union[str, "DomainEnum"]])

slots.dimension = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/dimension'], name="dimension", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/dimension'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.dimension, domain=None, range=Optional[Union[str, "DimensionEnum"]])

slots.aggregation_method = Slot(uri=MICROSCOPEMETRICS_SCHEMA['measurements/aggregation_method'], name="aggregation_method", curie=MICROSCOPEMETRICS_SCHEMA.curie('measurements/aggregation_method'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.aggregation_method, domain=None, range=Optional[Union[str, "AggregationMethod"]])

slots.field_illumination_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/field_illumination_images'], name="field_illumination_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/field_illumination_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.field_illumination_images, domain=None, range=Union[Union[dict, Image], list[Union[dict, Image]]])

slots.corner_fraction = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/corner_fraction'], name="corner_fraction", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/corner_fraction'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.corner_fraction, domain=None, range=float)

slots.sigma = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/sigma'], name="sigma", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/sigma'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.sigma, domain=None, range=float)

slots.center_region_intensity_fraction = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_region_intensity_fraction'], name="center_region_intensity_fraction", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_region_intensity_fraction'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_region_intensity_fraction, domain=None, range=Optional[Union[dict, CenterRegionIntensityFraction]])

slots.center_region_area_fraction = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_region_area_fraction'], name="center_region_area_fraction", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_region_area_fraction'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_region_area_fraction, domain=None, range=Optional[Union[dict, CenterRegionAreaFraction]])

slots.center_of_mass_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_of_mass_y'], name="center_of_mass_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_of_mass_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_of_mass_y, domain=None, range=Optional[Union[dict, CenterOfMassY]])

slots.center_of_mass_y_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_of_mass_y_relative'], name="center_of_mass_y_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_of_mass_y_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_of_mass_y_relative, domain=None, range=Optional[Union[dict, CenterOfMassYRelative]])

slots.center_of_mass_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_of_mass_x'], name="center_of_mass_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_of_mass_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_of_mass_x, domain=None, range=Optional[Union[dict, CenterOfMassX]])

slots.center_of_mass_x_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_of_mass_x_relative'], name="center_of_mass_x_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_of_mass_x_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_of_mass_x_relative, domain=None, range=Optional[Union[dict, CenterOfMassXRelative]])

slots.center_of_mass_distance_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_of_mass_distance_relative'], name="center_of_mass_distance_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_of_mass_distance_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_of_mass_distance_relative, domain=None, range=Optional[Union[dict, CenterOfMassDistanceRelative]])

slots.center_geometric_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_geometric_y'], name="center_geometric_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_geometric_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_geometric_y, domain=None, range=Optional[Union[dict, CenterGeometricY]])

slots.center_geometric_y_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_geometric_y_relative'], name="center_geometric_y_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_geometric_y_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_geometric_y_relative, domain=None, range=Optional[Union[dict, CenterGeometricYRelative]])

slots.center_geometric_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_geometric_x'], name="center_geometric_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_geometric_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_geometric_x, domain=None, range=Optional[Union[dict, CenterGeometricX]])

slots.center_geometric_x_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_geometric_x_relative'], name="center_geometric_x_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_geometric_x_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_geometric_x_relative, domain=None, range=Optional[Union[dict, CenterGeometricXRelative]])

slots.center_geometric_distance_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_geometric_distance_relative'], name="center_geometric_distance_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_geometric_distance_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_geometric_distance_relative, domain=None, range=Optional[Union[dict, CenterGeometricDistanceRelative]])

slots.center_fitted_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_fitted_y'], name="center_fitted_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_fitted_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_fitted_y, domain=None, range=Optional[Union[dict, CenterFittedY]])

slots.center_fitted_y_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_fitted_y_relative'], name="center_fitted_y_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_fitted_y_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_fitted_y_relative, domain=None, range=Optional[Union[dict, CenterFittedYRelative]])

slots.center_fitted_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_fitted_x'], name="center_fitted_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_fitted_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_fitted_x, domain=None, range=Optional[Union[dict, CenterFittedX]])

slots.center_fitted_x_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_fitted_x_relative'], name="center_fitted_x_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_fitted_x_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_fitted_x_relative, domain=None, range=Optional[Union[dict, CenterFittedXRelative]])

slots.center_fitted_distance_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/center_fitted_distance_relative'], name="center_fitted_distance_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/center_fitted_distance_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.center_fitted_distance_relative, domain=None, range=Optional[Union[dict, CenterFittedDistanceRelative]])

slots.max_intensity = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/max_intensity'], name="max_intensity", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/max_intensity'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.max_intensity, domain=None, range=Optional[Union[dict, MaxIntensity]])

slots.max_min_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/max_min_intensity_ratio'], name="max_min_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/max_min_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.max_min_intensity_ratio, domain=None, range=Optional[Union[dict, MaxMinIntensityRatio]])

slots.mean_corner_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/mean_corner_intensity_ratio'], name="mean_corner_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/mean_corner_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.mean_corner_intensity_ratio, domain=None, range=Optional[Union[dict, MeanCornerIntensityRatio]])

slots.min_corner_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/min_corner_intensity_ratio'], name="min_corner_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/min_corner_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.min_corner_intensity_ratio, domain=None, range=Optional[Union[dict, MinCornerIntensityRatio]])

slots.max_intensity_pos_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/max_intensity_pos_y'], name="max_intensity_pos_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/max_intensity_pos_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.max_intensity_pos_y, domain=None, range=Optional[Union[dict, MaxIntensityPosY]])

slots.max_intensity_pos_y_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/max_intensity_pos_y_relative'], name="max_intensity_pos_y_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/max_intensity_pos_y_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.max_intensity_pos_y_relative, domain=None, range=Optional[Union[dict, MaxIntensityPosYRelative]])

slots.max_intensity_pos_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/max_intensity_pos_x'], name="max_intensity_pos_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/max_intensity_pos_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.max_intensity_pos_x, domain=None, range=Optional[Union[dict, MaxIntensityPosX]])

slots.max_intensity_pos_x_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/max_intensity_pos_x_relative'], name="max_intensity_pos_x_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/max_intensity_pos_x_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.max_intensity_pos_x_relative, domain=None, range=Optional[Union[dict, MaxIntensityPosXRelative]])

slots.max_intensity_distance_relative = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/max_intensity_distance_relative'], name="max_intensity_distance_relative", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/max_intensity_distance_relative'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.max_intensity_distance_relative, domain=None, range=Optional[Union[dict, MaxIntensityDistanceRelative]])

slots.top_left_intensity_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/top_left_intensity_mean'], name="top_left_intensity_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/top_left_intensity_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.top_left_intensity_mean, domain=None, range=Optional[Union[dict, TopLeftIntensityMean]])

slots.top_left_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/top_left_intensity_ratio'], name="top_left_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/top_left_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.top_left_intensity_ratio, domain=None, range=Optional[Union[dict, TopLeftIntensityRatio]])

slots.top_center_intensity_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/top_center_intensity_mean'], name="top_center_intensity_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/top_center_intensity_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.top_center_intensity_mean, domain=None, range=Optional[Union[dict, TopCenterIntensityMean]])

slots.top_center_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/top_center_intensity_ratio'], name="top_center_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/top_center_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.top_center_intensity_ratio, domain=None, range=Optional[Union[dict, TopCenterIntensityRatio]])

slots.top_right_intensity_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/top_right_intensity_mean'], name="top_right_intensity_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/top_right_intensity_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.top_right_intensity_mean, domain=None, range=Optional[Union[dict, TopRightIntensityMean]])

slots.top_right_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/top_right_intensity_ratio'], name="top_right_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/top_right_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.top_right_intensity_ratio, domain=None, range=Optional[Union[dict, TopRightIntensityRatio]])

slots.middle_left_intensity_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/middle_left_intensity_mean'], name="middle_left_intensity_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/middle_left_intensity_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.middle_left_intensity_mean, domain=None, range=Optional[Union[dict, MiddleLeftIntensityMean]])

slots.middle_left_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/middle_left_intensity_ratio'], name="middle_left_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/middle_left_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.middle_left_intensity_ratio, domain=None, range=Optional[Union[dict, MiddleLeftIntensityRatio]])

slots.middle_center_intensity_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/middle_center_intensity_mean'], name="middle_center_intensity_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/middle_center_intensity_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.middle_center_intensity_mean, domain=None, range=Optional[Union[dict, MiddleCenterIntensityMean]])

slots.middle_center_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/middle_center_intensity_ratio'], name="middle_center_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/middle_center_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.middle_center_intensity_ratio, domain=None, range=Optional[Union[dict, MiddleCenterIntensityRatio]])

slots.middle_right_intensity_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/middle_right_intensity_mean'], name="middle_right_intensity_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/middle_right_intensity_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.middle_right_intensity_mean, domain=None, range=Optional[Union[dict, MiddleRightIntensityMean]])

slots.middle_right_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/middle_right_intensity_ratio'], name="middle_right_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/middle_right_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.middle_right_intensity_ratio, domain=None, range=Optional[Union[dict, MiddleRightIntensityRatio]])

slots.bottom_left_intensity_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/bottom_left_intensity_mean'], name="bottom_left_intensity_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/bottom_left_intensity_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.bottom_left_intensity_mean, domain=None, range=Optional[Union[dict, BottomLeftIntensityMean]])

slots.bottom_left_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/bottom_left_intensity_ratio'], name="bottom_left_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/bottom_left_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.bottom_left_intensity_ratio, domain=None, range=Optional[Union[dict, BottomLeftIntensityRatio]])

slots.bottom_center_intensity_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/bottom_center_intensity_mean'], name="bottom_center_intensity_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/bottom_center_intensity_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.bottom_center_intensity_mean, domain=None, range=Optional[Union[dict, BottomCenterIntensityMean]])

slots.bottom_center_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/bottom_center_intensity_ratio'], name="bottom_center_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/bottom_center_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.bottom_center_intensity_ratio, domain=None, range=Optional[Union[dict, BottomCenterIntensityRatio]])

slots.bottom_right_intensity_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/bottom_right_intensity_mean'], name="bottom_right_intensity_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/bottom_right_intensity_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.bottom_right_intensity_mean, domain=None, range=Optional[Union[dict, BottomRightIntensityMean]])

slots.bottom_right_intensity_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/bottom_right_intensity_ratio'], name="bottom_right_intensity_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/bottom_right_intensity_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.bottom_right_intensity_ratio, domain=None, range=Optional[Union[dict, BottomRightIntensityRatio]])

slots.psf_beads_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/psf_beads_images'], name="psf_beads_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/psf_beads_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.psf_beads_images, domain=None, range=Union[Union[dict, Image], list[Union[dict, Image]]])

slots.intensity_robust_z_score_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_robust_z_score_threshold'], name="intensity_robust_z_score_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_robust_z_score_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_robust_z_score_threshold, domain=None, range=float)

slots.considered_intensity_std_outlier_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_intensity_std_outlier_count'], name="considered_intensity_std_outlier_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_intensity_std_outlier_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_intensity_std_outlier_count, domain=None, range=Optional[int])

slots.considered_bad_fit_airy_z_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bad_fit_airy_z_count'], name="considered_bad_fit_airy_z_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bad_fit_airy_z_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bad_fit_airy_z_count, domain=None, range=Optional[int])

slots.considered_bad_fit_airy_y_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bad_fit_airy_y_count'], name="considered_bad_fit_airy_y_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bad_fit_airy_y_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bad_fit_airy_y_count, domain=None, range=Optional[int])

slots.considered_bad_fit_airy_x_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bad_fit_airy_x_count'], name="considered_bad_fit_airy_x_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bad_fit_airy_x_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bad_fit_airy_x_count, domain=None, range=Optional[int])

slots.considered_bad_fit_gaussian_z_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bad_fit_gaussian_z_count'], name="considered_bad_fit_gaussian_z_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bad_fit_gaussian_z_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bad_fit_gaussian_z_count, domain=None, range=Optional[int])

slots.considered_bad_fit_gaussian_y_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bad_fit_gaussian_y_count'], name="considered_bad_fit_gaussian_y_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bad_fit_gaussian_y_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bad_fit_gaussian_y_count, domain=None, range=Optional[int])

slots.considered_bad_fit_gaussian_x_count = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bad_fit_gaussian_x_count'], name="considered_bad_fit_gaussian_x_count", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bad_fit_gaussian_x_count'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.considered_bad_fit_gaussian_x_count, domain=None, range=Optional[int])

slots.intensity_integrated_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_integrated_mean'], name="intensity_integrated_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_integrated_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_integrated_mean, domain=None, range=Optional[float])

slots.intensity_integrated_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_integrated_median'], name="intensity_integrated_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_integrated_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_integrated_median, domain=None, range=Optional[float])

slots.intensity_integrated_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_integrated_std'], name="intensity_integrated_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_integrated_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_integrated_std, domain=None, range=Optional[float])

slots.intensity_max_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_max_mean'], name="intensity_max_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_max_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_max_mean, domain=None, range=Optional[float])

slots.intensity_max_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_max_median'], name="intensity_max_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_max_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_max_median, domain=None, range=Optional[float])

slots.intensity_max_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_max_std'], name="intensity_max_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_max_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_max_std, domain=None, range=Optional[float])

slots.intensity_min_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_min_mean'], name="intensity_min_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_min_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_min_mean, domain=None, range=Optional[float])

slots.intensity_min_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_min_median'], name="intensity_min_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_min_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_min_median, domain=None, range=Optional[float])

slots.intensity_min_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_min_std'], name="intensity_min_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_min_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_min_std, domain=None, range=Optional[float])

slots.intensity_std_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_std_mean'], name="intensity_std_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_std_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_std_mean, domain=None, range=Optional[float])

slots.intensity_std_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_std_median'], name="intensity_std_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_std_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_std_median, domain=None, range=Optional[float])

slots.intensity_std_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/intensity_std_std'], name="intensity_std_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/intensity_std_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.intensity_std_std, domain=None, range=Optional[float])

slots.fit_airy_r2_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_airy_r2_z_mean'], name="fit_airy_r2_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_airy_r2_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_airy_r2_z_mean, domain=None, range=Optional[float])

slots.fit_airy_r2_z_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_airy_r2_z_median'], name="fit_airy_r2_z_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_airy_r2_z_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_airy_r2_z_median, domain=None, range=Optional[float])

slots.fit_airy_r2_z_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_airy_r2_z_std'], name="fit_airy_r2_z_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_airy_r2_z_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_airy_r2_z_std, domain=None, range=Optional[float])

slots.fit_airy_r2_y_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_airy_r2_y_mean'], name="fit_airy_r2_y_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_airy_r2_y_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_airy_r2_y_mean, domain=None, range=Optional[float])

slots.fit_airy_r2_y_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_airy_r2_y_median'], name="fit_airy_r2_y_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_airy_r2_y_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_airy_r2_y_median, domain=None, range=Optional[float])

slots.fit_airy_r2_y_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_airy_r2_y_std'], name="fit_airy_r2_y_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_airy_r2_y_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_airy_r2_y_std, domain=None, range=Optional[float])

slots.fit_airy_r2_x_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_airy_r2_x_mean'], name="fit_airy_r2_x_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_airy_r2_x_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_airy_r2_x_mean, domain=None, range=Optional[float])

slots.fit_airy_r2_x_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_airy_r2_x_median'], name="fit_airy_r2_x_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_airy_r2_x_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_airy_r2_x_median, domain=None, range=Optional[float])

slots.fit_airy_r2_x_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_airy_r2_x_std'], name="fit_airy_r2_x_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_airy_r2_x_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_airy_r2_x_std, domain=None, range=Optional[float])

slots.fit_gaussian_r2_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_gaussian_r2_z_mean'], name="fit_gaussian_r2_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_gaussian_r2_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_gaussian_r2_z_mean, domain=None, range=Optional[float])

slots.fit_gaussian_r2_z_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_gaussian_r2_z_median'], name="fit_gaussian_r2_z_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_gaussian_r2_z_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_gaussian_r2_z_median, domain=None, range=Optional[float])

slots.fit_gaussian_r2_z_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_gaussian_r2_z_std'], name="fit_gaussian_r2_z_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_gaussian_r2_z_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_gaussian_r2_z_std, domain=None, range=Optional[float])

slots.fit_gaussian_r2_y_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_gaussian_r2_y_mean'], name="fit_gaussian_r2_y_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_gaussian_r2_y_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_gaussian_r2_y_mean, domain=None, range=Optional[float])

slots.fit_gaussian_r2_y_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_gaussian_r2_y_median'], name="fit_gaussian_r2_y_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_gaussian_r2_y_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_gaussian_r2_y_median, domain=None, range=Optional[float])

slots.fit_gaussian_r2_y_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_gaussian_r2_y_std'], name="fit_gaussian_r2_y_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_gaussian_r2_y_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_gaussian_r2_y_std, domain=None, range=Optional[float])

slots.fit_gaussian_r2_x_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_gaussian_r2_x_mean'], name="fit_gaussian_r2_x_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_gaussian_r2_x_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_gaussian_r2_x_mean, domain=None, range=Optional[float])

slots.fit_gaussian_r2_x_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_gaussian_r2_x_median'], name="fit_gaussian_r2_x_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_gaussian_r2_x_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_gaussian_r2_x_median, domain=None, range=Optional[float])

slots.fit_gaussian_r2_x_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fit_gaussian_r2_x_std'], name="fit_gaussian_r2_x_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fit_gaussian_r2_x_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fit_gaussian_r2_x_std, domain=None, range=Optional[float])

slots.fwhm_pixel_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_pixel_z_mean'], name="fwhm_pixel_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_pixel_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_pixel_z_mean, domain=None, range=Optional[float])

slots.fwhm_pixel_z_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_pixel_z_median'], name="fwhm_pixel_z_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_pixel_z_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_pixel_z_median, domain=None, range=Optional[float])

slots.fwhm_pixel_z_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_pixel_z_std'], name="fwhm_pixel_z_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_pixel_z_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_pixel_z_std, domain=None, range=Optional[float])

slots.fwhm_pixel_y_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_pixel_y_mean'], name="fwhm_pixel_y_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_pixel_y_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_pixel_y_mean, domain=None, range=Optional[float])

slots.fwhm_pixel_y_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_pixel_y_median'], name="fwhm_pixel_y_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_pixel_y_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_pixel_y_median, domain=None, range=Optional[float])

slots.fwhm_pixel_y_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_pixel_y_std'], name="fwhm_pixel_y_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_pixel_y_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_pixel_y_std, domain=None, range=Optional[float])

slots.fwhm_pixel_x_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_pixel_x_mean'], name="fwhm_pixel_x_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_pixel_x_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_pixel_x_mean, domain=None, range=Optional[float])

slots.fwhm_pixel_x_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_pixel_x_median'], name="fwhm_pixel_x_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_pixel_x_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_pixel_x_median, domain=None, range=Optional[float])

slots.fwhm_pixel_x_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_pixel_x_std'], name="fwhm_pixel_x_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_pixel_x_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_pixel_x_std, domain=None, range=Optional[float])

slots.fwhm_micron_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_micron_z_mean'], name="fwhm_micron_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_micron_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_micron_z_mean, domain=None, range=Optional[float])

slots.fwhm_micron_z_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_micron_z_median'], name="fwhm_micron_z_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_micron_z_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_micron_z_median, domain=None, range=Optional[float])

slots.fwhm_micron_z_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_micron_z_std'], name="fwhm_micron_z_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_micron_z_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_micron_z_std, domain=None, range=Optional[float])

slots.fwhm_micron_y_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_micron_y_mean'], name="fwhm_micron_y_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_micron_y_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_micron_y_mean, domain=None, range=Optional[float])

slots.fwhm_micron_y_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_micron_y_median'], name="fwhm_micron_y_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_micron_y_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_micron_y_median, domain=None, range=Optional[float])

slots.fwhm_micron_y_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_micron_y_std'], name="fwhm_micron_y_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_micron_y_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_micron_y_std, domain=None, range=Optional[float])

slots.fwhm_micron_x_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_micron_x_mean'], name="fwhm_micron_x_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_micron_x_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_micron_x_mean, domain=None, range=Optional[float])

slots.fwhm_micron_x_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_micron_x_median'], name="fwhm_micron_x_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_micron_x_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_micron_x_median, domain=None, range=Optional[float])

slots.fwhm_micron_x_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_micron_x_std'], name="fwhm_micron_x_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_micron_x_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_micron_x_std, domain=None, range=Optional[float])

slots.fwhm_lateral_asymmetry_ratio_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_lateral_asymmetry_ratio_mean'], name="fwhm_lateral_asymmetry_ratio_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_lateral_asymmetry_ratio_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_lateral_asymmetry_ratio_mean, domain=None, range=Optional[float])

slots.fwhm_lateral_asymmetry_ratio_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_lateral_asymmetry_ratio_median'], name="fwhm_lateral_asymmetry_ratio_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_lateral_asymmetry_ratio_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_lateral_asymmetry_ratio_median, domain=None, range=Optional[float])

slots.fwhm_lateral_asymmetry_ratio_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_lateral_asymmetry_ratio_std'], name="fwhm_lateral_asymmetry_ratio_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_lateral_asymmetry_ratio_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_lateral_asymmetry_ratio_std, domain=None, range=Optional[float])

slots.fwhm_axial_asymmetry_ratio_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_axial_asymmetry_ratio_mean'], name="fwhm_axial_asymmetry_ratio_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_axial_asymmetry_ratio_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_axial_asymmetry_ratio_mean, domain=None, range=Optional[float])

slots.fwhm_axial_asymmetry_ratio_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_axial_asymmetry_ratio_median'], name="fwhm_axial_asymmetry_ratio_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_axial_asymmetry_ratio_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_axial_asymmetry_ratio_median, domain=None, range=Optional[float])

slots.fwhm_axial_asymmetry_ratio_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/fwhm_axial_asymmetry_ratio_std'], name="fwhm_axial_asymmetry_ratio_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/fwhm_axial_asymmetry_ratio_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fwhm_axial_asymmetry_ratio_std, domain=None, range=Optional[float])

slots.average_bead_fit_airy_r2_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fit_airy_r2_z'], name="average_bead_fit_airy_r2_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fit_airy_r2_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fit_airy_r2_z, domain=None, range=Optional[float])

slots.average_bead_fit_airy_r2_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fit_airy_r2_y'], name="average_bead_fit_airy_r2_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fit_airy_r2_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fit_airy_r2_y, domain=None, range=Optional[float])

slots.average_bead_fit_airy_r2_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fit_airy_r2_x'], name="average_bead_fit_airy_r2_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fit_airy_r2_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fit_airy_r2_x, domain=None, range=Optional[float])

slots.average_bead_fit_gaussian_r2_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fit_gaussian_r2_z'], name="average_bead_fit_gaussian_r2_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fit_gaussian_r2_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fit_gaussian_r2_z, domain=None, range=Optional[float])

slots.average_bead_fit_gaussian_r2_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fit_gaussian_r2_y'], name="average_bead_fit_gaussian_r2_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fit_gaussian_r2_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fit_gaussian_r2_y, domain=None, range=Optional[float])

slots.average_bead_fit_gaussian_r2_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fit_gaussian_r2_x'], name="average_bead_fit_gaussian_r2_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fit_gaussian_r2_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fit_gaussian_r2_x, domain=None, range=Optional[float])

slots.average_bead_fwhm_pixel_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fwhm_pixel_z'], name="average_bead_fwhm_pixel_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fwhm_pixel_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fwhm_pixel_z, domain=None, range=Optional[float])

slots.average_bead_fwhm_pixel_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fwhm_pixel_y'], name="average_bead_fwhm_pixel_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fwhm_pixel_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fwhm_pixel_y, domain=None, range=Optional[float])

slots.average_bead_fwhm_pixel_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fwhm_pixel_x'], name="average_bead_fwhm_pixel_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fwhm_pixel_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fwhm_pixel_x, domain=None, range=Optional[float])

slots.average_bead_fwhm_micron_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fwhm_micron_z'], name="average_bead_fwhm_micron_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fwhm_micron_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fwhm_micron_z, domain=None, range=Optional[float])

slots.average_bead_fwhm_micron_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fwhm_micron_y'], name="average_bead_fwhm_micron_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fwhm_micron_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fwhm_micron_y, domain=None, range=Optional[float])

slots.average_bead_fwhm_micron_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fwhm_micron_x'], name="average_bead_fwhm_micron_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fwhm_micron_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fwhm_micron_x, domain=None, range=Optional[float])

slots.average_bead_fwhm_lateral_asymmetry_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fwhm_lateral_asymmetry_ratio'], name="average_bead_fwhm_lateral_asymmetry_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fwhm_lateral_asymmetry_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fwhm_lateral_asymmetry_ratio, domain=None, range=Optional[float])

slots.average_bead_fwhm_axial_asymmetry_ratio = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_fwhm_axial_asymmetry_ratio'], name="average_bead_fwhm_axial_asymmetry_ratio", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_fwhm_axial_asymmetry_ratio'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_fwhm_axial_asymmetry_ratio, domain=None, range=Optional[float])

slots.average_bead_intensity_integrated = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_intensity_integrated'], name="average_bead_intensity_integrated", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_intensity_integrated'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_intensity_integrated, domain=None, range=Optional[float])

slots.average_bead_intensity_max = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_intensity_max'], name="average_bead_intensity_max", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_intensity_max'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_intensity_max, domain=None, range=Optional[float])

slots.average_bead_intensity_min = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_intensity_min'], name="average_bead_intensity_min", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_intensity_min'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_intensity_min, domain=None, range=Optional[float])

slots.average_bead_intensity_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead_intensity_std'], name="average_bead_intensity_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead_intensity_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.average_bead_intensity_std, domain=None, range=Optional[float])

slots.multiwavelength_beads_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/multiwavelength_beads_images'], name="multiwavelength_beads_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/multiwavelength_beads_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.multiwavelength_beads_images, domain=None, range=Union[Union[dict, Image], list[Union[dict, Image]]])

slots.reference_channel_nr = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/reference_channel_nr'], name="reference_channel_nr", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/reference_channel_nr'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.reference_channel_nr, domain=None, range=int)

slots.robust_z_score_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/robust_z_score_threshold'], name="robust_z_score_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/robust_z_score_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.robust_z_score_threshold, domain=None, range=float)

slots.reference_channel_name = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/reference_channel_name'], name="reference_channel_name", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/reference_channel_name'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.reference_channel_name, domain=None, range=Optional[str])

slots.translation_abs_mean_pixel_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_mean_pixel_x'], name="translation_abs_mean_pixel_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_mean_pixel_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_mean_pixel_x, domain=None, range=Optional[float])

slots.translation_abs_median_pixel_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_median_pixel_x'], name="translation_abs_median_pixel_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_median_pixel_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_median_pixel_x, domain=None, range=Optional[float])

slots.translation_abs_std_pixel_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_std_pixel_x'], name="translation_abs_std_pixel_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_std_pixel_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_std_pixel_x, domain=None, range=Optional[float])

slots.translation_abs_mean_pixel_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_mean_pixel_y'], name="translation_abs_mean_pixel_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_mean_pixel_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_mean_pixel_y, domain=None, range=Optional[float])

slots.translation_abs_median_pixel_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_median_pixel_y'], name="translation_abs_median_pixel_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_median_pixel_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_median_pixel_y, domain=None, range=Optional[float])

slots.translation_abs_std_pixel_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_std_pixel_y'], name="translation_abs_std_pixel_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_std_pixel_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_std_pixel_y, domain=None, range=Optional[float])

slots.translation_abs_mean_pixel_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_mean_pixel_z'], name="translation_abs_mean_pixel_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_mean_pixel_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_mean_pixel_z, domain=None, range=Optional[float])

slots.translation_abs_median_pixel_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_median_pixel_z'], name="translation_abs_median_pixel_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_median_pixel_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_median_pixel_z, domain=None, range=Optional[float])

slots.translation_abs_std_pixel_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_std_pixel_z'], name="translation_abs_std_pixel_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_std_pixel_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_std_pixel_z, domain=None, range=Optional[float])

slots.translation_abs_mean_micron_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_mean_micron_x'], name="translation_abs_mean_micron_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_mean_micron_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_mean_micron_x, domain=None, range=Optional[float])

slots.translation_abs_median_micron_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_median_micron_x'], name="translation_abs_median_micron_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_median_micron_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_median_micron_x, domain=None, range=Optional[float])

slots.translation_abs_std_micron_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_std_micron_x'], name="translation_abs_std_micron_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_std_micron_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_std_micron_x, domain=None, range=Optional[float])

slots.translation_abs_mean_micron_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_mean_micron_y'], name="translation_abs_mean_micron_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_mean_micron_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_mean_micron_y, domain=None, range=Optional[float])

slots.translation_abs_median_micron_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_median_micron_y'], name="translation_abs_median_micron_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_median_micron_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_median_micron_y, domain=None, range=Optional[float])

slots.translation_abs_std_micron_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_std_micron_y'], name="translation_abs_std_micron_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_std_micron_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_std_micron_y, domain=None, range=Optional[float])

slots.translation_abs_mean_micron_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_mean_micron_z'], name="translation_abs_mean_micron_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_mean_micron_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_mean_micron_z, domain=None, range=Optional[float])

slots.translation_abs_median_micron_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_median_micron_z'], name="translation_abs_median_micron_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_median_micron_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_median_micron_z, domain=None, range=Optional[float])

slots.translation_abs_std_micron_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/translation_abs_std_micron_z'], name="translation_abs_std_micron_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/translation_abs_std_micron_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.translation_abs_std_micron_z, domain=None, range=Optional[float])

slots.distance_mean_micron_3d = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/distance_mean_micron_3d'], name="distance_mean_micron_3d", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/distance_mean_micron_3d'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.distance_mean_micron_3d, domain=None, range=Optional[float])

slots.distance_median_micron_3d = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/distance_median_micron_3d'], name="distance_median_micron_3d", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/distance_median_micron_3d'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.distance_median_micron_3d, domain=None, range=Optional[float])

slots.distance_std_micron_3d = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/distance_std_micron_3d'], name="distance_std_micron_3d", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/distance_std_micron_3d'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.distance_std_micron_3d, domain=None, range=Optional[float])

slots.rotation_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/coregistration/rotation_z_mean'], name="rotation_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/coregistration/rotation_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.rotation_z_mean, domain=None, range=Optional[float])

slots.power_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_measurements'], name="power_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_measurements, domain=None, range=Union[Union[dict, PowerMeasurement], list[Union[dict, PowerMeasurement]]])

slots.light_source = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/light_source'], name="light_source", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/light_source'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.light_source, domain=None, range=Optional[Union[dict, LightSource]])

slots.measuring_location = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/measuring_location'], name="measuring_location", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/measuring_location'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.measuring_location, domain=None, range=Optional[Union[str, "MeasuringLocationEnum"]])

slots.wavelength_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/wavelength_nm'], name="wavelength_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/wavelength_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.wavelength_nm, domain=None, range=Optional[float])

slots.power_meter = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_meter'], name="power_meter", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_meter'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_meter, domain=None, range=Optional[Union[dict, PowerMeter]])

slots.power_set_point = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_set_point'], name="power_set_point", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_set_point'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_set_point, domain=None, range=Optional[float])

slots.power_mw = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_mw'], name="power_mw", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_mw'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_mw, domain=None, range=Optional[float])

slots.integration_time_seconds = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/integration_time_seconds'], name="integration_time_seconds", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/integration_time_seconds'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.integration_time_seconds, domain=None, range=Optional[float])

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

slots.nr_of_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/nr_of_measurements'], name="nr_of_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/nr_of_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.nr_of_measurements, domain=None, range=Optional[int])

slots.power_mean_mw = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_mean_mw'], name="power_mean_mw", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_mean_mw'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_mean_mw, domain=None, range=Optional[float])

slots.power_median_mw = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_median_mw'], name="power_median_mw", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_median_mw'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_median_mw, domain=None, range=Optional[float])

slots.power_std_mw = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_std_mw'], name="power_std_mw", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_std_mw'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_std_mw, domain=None, range=Optional[float])

slots.power_min_mw = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_min_mw'], name="power_min_mw", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_min_mw'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_min_mw, domain=None, range=Optional[float])

slots.power_max_mw = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_max_mw'], name="power_max_mw", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_max_mw'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_max_mw, domain=None, range=Optional[float])

slots.power_linearity_start_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_linearity_start_datetime'], name="power_linearity_start_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_linearity_start_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_linearity_start_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.power_linearity_end_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_linearity_end_datetime'], name="power_linearity_end_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_linearity_end_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_linearity_end_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.power_linearity_slope = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_linearity_slope'], name="power_linearity_slope", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_linearity_slope'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_linearity_slope, domain=None, range=Optional[float])

slots.power_linearity_intercept = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_linearity_intercept'], name="power_linearity_intercept", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_linearity_intercept'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_linearity_intercept, domain=None, range=Optional[float])

slots.power_linearity_coefficient_of_determination = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_linearity_coefficient_of_determination'], name="power_linearity_coefficient_of_determination", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_linearity_coefficient_of_determination'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_linearity_coefficient_of_determination, domain=None, range=Optional[float])

slots.power_linearity_p_value = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_linearity_p_value'], name="power_linearity_p_value", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_linearity_p_value'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_linearity_p_value, domain=None, range=Optional[float])

slots.power_linearity_std_err = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/power_linearity_std_err'], name="power_linearity_std_err", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/power_linearity_std_err'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.power_linearity_std_err, domain=None, range=Optional[float])

slots.short_term_power_stability_start_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/short_term_power_stability_start_datetime'], name="short_term_power_stability_start_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/short_term_power_stability_start_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.short_term_power_stability_start_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.short_term_power_stability_end_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/short_term_power_stability_end_datetime'], name="short_term_power_stability_end_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/short_term_power_stability_end_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.short_term_power_stability_end_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.short_term_power_stability = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/short_term_power_stability'], name="short_term_power_stability", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/short_term_power_stability'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.short_term_power_stability, domain=None, range=Optional[float])

slots.long_term_power_stability_start_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/long_term_power_stability_start_datetime'], name="long_term_power_stability_start_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/long_term_power_stability_start_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.long_term_power_stability_start_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.long_term_power_stability_end_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/long_term_power_stability_end_datetime'], name="long_term_power_stability_end_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/long_term_power_stability_end_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.long_term_power_stability_end_datetime, domain=None, range=Optional[Union[str, XSDDateTime]])

slots.long_term_power_stability = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/long_term_power_stability'], name="long_term_power_stability", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/long_term_power_stability'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.long_term_power_stability, domain=None, range=Optional[float])

slots.beads_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/beads_images'], name="beads_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/beads_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.beads_images, domain=None, range=Union[Union[dict, Image], list[Union[dict, Image]]])

slots.analysis_rois = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/analysis_rois'], name="analysis_rois", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/analysis_rois'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.analysis_rois, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.reference_frame_nr = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/reference_frame_nr'], name="reference_frame_nr", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/reference_frame_nr'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.reference_frame_nr, domain=None, range=int)

slots.mean_square_displacements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/mean_square_displacements'], name="mean_square_displacements", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/mean_square_displacements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.mean_square_displacements, domain=None, range=Optional[Union[dict, Table]])

slots.stabilization_timepoint_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/stabilization_timepoint_x'], name="stabilization_timepoint_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/stabilization_timepoint_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.stabilization_timepoint_x, domain=None, range=Optional[int])

slots.stabilization_timepoint_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/stabilization_timepoint_y'], name="stabilization_timepoint_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/stabilization_timepoint_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.stabilization_timepoint_y, domain=None, range=Optional[int])

slots.stabilization_timepoint_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/stabilization_timepoint_z'], name="stabilization_timepoint_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/stabilization_timepoint_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.stabilization_timepoint_z, domain=None, range=Optional[int])

slots.stabilization_timepoint_3d = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/stabilization_timepoint_3d'], name="stabilization_timepoint_3d", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/stabilization_timepoint_3d'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.stabilization_timepoint_3d, domain=None, range=Optional[int])

slots.relative_position_pixel_x_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_pixel_x_mean'], name="relative_position_pixel_x_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_pixel_x_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_pixel_x_mean, domain=None, range=Optional[float])

slots.relative_position_pixel_x_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_pixel_x_median'], name="relative_position_pixel_x_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_pixel_x_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_pixel_x_median, domain=None, range=Optional[float])

slots.relative_position_pixel_x_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_pixel_x_std'], name="relative_position_pixel_x_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_pixel_x_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_pixel_x_std, domain=None, range=Optional[float])

slots.relative_position_pixel_y_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_pixel_y_mean'], name="relative_position_pixel_y_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_pixel_y_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_pixel_y_mean, domain=None, range=Optional[float])

slots.relative_position_pixel_y_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_pixel_y_median'], name="relative_position_pixel_y_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_pixel_y_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_pixel_y_median, domain=None, range=Optional[float])

slots.relative_position_pixel_y_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_pixel_y_std'], name="relative_position_pixel_y_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_pixel_y_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_pixel_y_std, domain=None, range=Optional[float])

slots.relative_position_pixel_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_pixel_z_mean'], name="relative_position_pixel_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_pixel_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_pixel_z_mean, domain=None, range=Optional[float])

slots.relative_position_pixel_z_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_pixel_z_median'], name="relative_position_pixel_z_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_pixel_z_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_pixel_z_median, domain=None, range=Optional[float])

slots.relative_position_pixel_z_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_pixel_z_std'], name="relative_position_pixel_z_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_pixel_z_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_pixel_z_std, domain=None, range=Optional[float])

slots.relative_position_micron_x_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_micron_x_mean'], name="relative_position_micron_x_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_micron_x_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_micron_x_mean, domain=None, range=Optional[float])

slots.relative_position_micron_x_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_micron_x_median'], name="relative_position_micron_x_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_micron_x_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_micron_x_median, domain=None, range=Optional[float])

slots.relative_position_micron_x_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_micron_x_std'], name="relative_position_micron_x_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_micron_x_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_micron_x_std, domain=None, range=Optional[float])

slots.relative_position_micron_y_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_micron_y_mean'], name="relative_position_micron_y_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_micron_y_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_micron_y_mean, domain=None, range=Optional[float])

slots.relative_position_micron_y_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_micron_y_median'], name="relative_position_micron_y_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_micron_y_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_micron_y_median, domain=None, range=Optional[float])

slots.relative_position_micron_y_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_micron_y_std'], name="relative_position_micron_y_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_micron_y_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_micron_y_std, domain=None, range=Optional[float])

slots.relative_position_micron_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_micron_z_mean'], name="relative_position_micron_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_micron_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_micron_z_mean, domain=None, range=Optional[float])

slots.relative_position_micron_z_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_micron_z_median'], name="relative_position_micron_z_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_micron_z_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_micron_z_median, domain=None, range=Optional[float])

slots.relative_position_micron_z_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/relative_position_micron_z_std'], name="relative_position_micron_z_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/relative_position_micron_z_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.relative_position_micron_z_std, domain=None, range=Optional[float])

slots.displacement_pixel_x_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_pixel_x_mean'], name="displacement_pixel_x_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_pixel_x_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_pixel_x_mean, domain=None, range=Optional[float])

slots.displacement_pixel_x_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_pixel_x_median'], name="displacement_pixel_x_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_pixel_x_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_pixel_x_median, domain=None, range=Optional[float])

slots.displacement_pixel_x_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_pixel_x_std'], name="displacement_pixel_x_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_pixel_x_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_pixel_x_std, domain=None, range=Optional[float])

slots.displacement_pixel_y_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_pixel_y_mean'], name="displacement_pixel_y_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_pixel_y_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_pixel_y_mean, domain=None, range=Optional[float])

slots.displacement_pixel_y_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_pixel_y_median'], name="displacement_pixel_y_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_pixel_y_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_pixel_y_median, domain=None, range=Optional[float])

slots.displacement_pixel_y_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_pixel_y_std'], name="displacement_pixel_y_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_pixel_y_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_pixel_y_std, domain=None, range=Optional[float])

slots.displacement_pixel_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_pixel_z_mean'], name="displacement_pixel_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_pixel_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_pixel_z_mean, domain=None, range=Optional[float])

slots.displacement_pixel_z_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_pixel_z_median'], name="displacement_pixel_z_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_pixel_z_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_pixel_z_median, domain=None, range=Optional[float])

slots.displacement_pixel_z_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_pixel_z_std'], name="displacement_pixel_z_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_pixel_z_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_pixel_z_std, domain=None, range=Optional[float])

slots.displacement_micron_x_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_x_mean'], name="displacement_micron_x_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_x_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_x_mean, domain=None, range=Optional[float])

slots.displacement_micron_x_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_x_median'], name="displacement_micron_x_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_x_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_x_median, domain=None, range=Optional[float])

slots.displacement_micron_x_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_x_std'], name="displacement_micron_x_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_x_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_x_std, domain=None, range=Optional[float])

slots.displacement_micron_y_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_y_mean'], name="displacement_micron_y_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_y_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_y_mean, domain=None, range=Optional[float])

slots.displacement_micron_y_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_y_median'], name="displacement_micron_y_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_y_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_y_median, domain=None, range=Optional[float])

slots.displacement_micron_y_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_y_std'], name="displacement_micron_y_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_y_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_y_std, domain=None, range=Optional[float])

slots.displacement_micron_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_z_mean'], name="displacement_micron_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_z_mean, domain=None, range=Optional[float])

slots.displacement_micron_z_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_z_median'], name="displacement_micron_z_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_z_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_z_median, domain=None, range=Optional[float])

slots.displacement_micron_z_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_z_std'], name="displacement_micron_z_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_z_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_z_std, domain=None, range=Optional[float])

slots.displacement_micron_3d_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_3d_mean'], name="displacement_micron_3d_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_3d_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_3d_mean, domain=None, range=Optional[float])

slots.displacement_micron_3d_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_3d_median'], name="displacement_micron_3d_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_3d_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_3d_median, domain=None, range=Optional[float])

slots.displacement_micron_3d_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/displacement_micron_3d_std'], name="displacement_micron_3d_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/displacement_micron_3d_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.displacement_micron_3d_std, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_x_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_x_mean'], name="velocity_micron_per_sec_x_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_x_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_x_mean, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_x_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_x_median'], name="velocity_micron_per_sec_x_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_x_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_x_median, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_x_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_x_std'], name="velocity_micron_per_sec_x_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_x_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_x_std, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_y_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_y_mean'], name="velocity_micron_per_sec_y_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_y_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_y_mean, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_y_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_y_median'], name="velocity_micron_per_sec_y_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_y_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_y_median, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_y_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_y_std'], name="velocity_micron_per_sec_y_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_y_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_y_std, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_z_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_z_mean'], name="velocity_micron_per_sec_z_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_z_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_z_mean, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_z_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_z_median'], name="velocity_micron_per_sec_z_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_z_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_z_median, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_z_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_z_std'], name="velocity_micron_per_sec_z_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_z_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_z_std, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_3d_mean = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_3d_mean'], name="velocity_micron_per_sec_3d_mean", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_3d_mean'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_3d_mean, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_3d_median = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_3d_median'], name="velocity_micron_per_sec_3d_median", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_3d_median'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_3d_median, domain=None, range=Optional[float])

slots.velocity_micron_per_sec_3d_std = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/velocity_micron_per_sec_3d_std'], name="velocity_micron_per_sec_3d_std", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/velocity_micron_per_sec_3d_std'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.velocity_micron_per_sec_3d_std, domain=None, range=Optional[float])

slots.msd_slope_pixel_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_slope_pixel_x'], name="msd_slope_pixel_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_slope_pixel_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_slope_pixel_x, domain=None, range=Optional[float])

slots.msd_slope_pixel_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_slope_pixel_y'], name="msd_slope_pixel_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_slope_pixel_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_slope_pixel_y, domain=None, range=Optional[float])

slots.msd_slope_pixel_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_slope_pixel_z'], name="msd_slope_pixel_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_slope_pixel_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_slope_pixel_z, domain=None, range=Optional[float])

slots.msd_slope_micron_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_slope_micron_x'], name="msd_slope_micron_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_slope_micron_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_slope_micron_x, domain=None, range=Optional[float])

slots.msd_slope_micron_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_slope_micron_y'], name="msd_slope_micron_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_slope_micron_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_slope_micron_y, domain=None, range=Optional[float])

slots.msd_slope_micron_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_slope_micron_z'], name="msd_slope_micron_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_slope_micron_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_slope_micron_z, domain=None, range=Optional[float])

slots.msd_slope_micron_3d = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_slope_micron_3d'], name="msd_slope_micron_3d", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_slope_micron_3d'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_slope_micron_3d, domain=None, range=Optional[float])

slots.msd_intercept_pixel_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_intercept_pixel_x'], name="msd_intercept_pixel_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_intercept_pixel_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_intercept_pixel_x, domain=None, range=Optional[float])

slots.msd_intercept_pixel_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_intercept_pixel_y'], name="msd_intercept_pixel_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_intercept_pixel_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_intercept_pixel_y, domain=None, range=Optional[float])

slots.msd_intercept_pixel_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_intercept_pixel_z'], name="msd_intercept_pixel_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_intercept_pixel_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_intercept_pixel_z, domain=None, range=Optional[float])

slots.msd_intercept_micron_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_intercept_micron_x'], name="msd_intercept_micron_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_intercept_micron_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_intercept_micron_x, domain=None, range=Optional[float])

slots.msd_intercept_micron_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_intercept_micron_y'], name="msd_intercept_micron_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_intercept_micron_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_intercept_micron_y, domain=None, range=Optional[float])

slots.msd_intercept_micron_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_intercept_micron_z'], name="msd_intercept_micron_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_intercept_micron_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_intercept_micron_z, domain=None, range=Optional[float])

slots.msd_intercept_micron_3d = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_intercept_micron_3d'], name="msd_intercept_micron_3d", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_intercept_micron_3d'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_intercept_micron_3d, domain=None, range=Optional[float])

slots.msd_r2_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_r2_x'], name="msd_r2_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_r2_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_r2_x, domain=None, range=Optional[float])

slots.msd_r2_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_r2_y'], name="msd_r2_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_r2_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_r2_y, domain=None, range=Optional[float])

slots.msd_r2_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_r2_z'], name="msd_r2_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_r2_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_r2_z, domain=None, range=Optional[float])

slots.msd_r2_3d = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/stage_drift/msd_r2_3d'], name="msd_r2_3d", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/stage_drift/msd_r2_3d'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.msd_r2_3d, domain=None, range=Optional[float])

slots.user_experiment_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/user_experiment_images'], name="user_experiment_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/user_experiment_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.user_experiment_images, domain=None, range=Union[Union[dict, Image], list[Union[dict, Image]]])

slots.orthogonal_rois = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/orthogonal_rois'], name="orthogonal_rois", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/orthogonal_rois'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.orthogonal_rois, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.profile_rois = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/profile_rois'], name="profile_rois", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/profile_rois'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.profile_rois, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.variation_coefficient = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/variation_coefficient'], name="variation_coefficient", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/variation_coefficient'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.variation_coefficient, domain=None, range=Optional[float])

slots.saturated_channels = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/saturated_channels'], name="saturated_channels", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/saturated_channels'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.saturated_channels, domain=None, range=Optional[int])

slots.namedObject__name = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/name'], name="namedObject__name", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/name'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.namedObject__name, domain=None, range=Optional[str])

slots.namedObject__description = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/description'], name="namedObject__description", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/description'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.namedObject__description, domain=None, range=Optional[str])

slots.protocol__version = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/version'], name="protocol__version", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/version'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.protocol__version, domain=None, range=str)

slots.protocol__authors = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/authors'], name="protocol__authors", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/authors'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.protocol__authors, domain=None, range=Optional[Union[Union[dict, Experimenter], list[Union[dict, Experimenter]]]])

slots.protocol__url = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/url'], name="protocol__url", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/url'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.protocol__url, domain=None, range=str)

slots.experimenter__orcid = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/orcid'], name="experimenter__orcid", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/orcid'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.experimenter__orcid, domain=None, range=Optional[str])

slots.comment__comment_datetime = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/comment_datetime'], name="comment__comment_datetime", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/comment_datetime'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment__comment_datetime, domain=None, range=Union[str, XSDDateTime])

slots.comment__author = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/author'], name="comment__author", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/author'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment__author, domain=None, range=Optional[Union[dict, Experimenter]])

slots.comment__comment_type = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/comment_type'], name="comment__comment_type", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/comment_type'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment__comment_type, domain=None, range=Union[str, "CommentTypesEnum"])

slots.comment__text = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/text'], name="comment__text", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/text'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.comment__text, domain=None, range=str)

slots.metricsDatasetCollection__dataset_collection = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/dataset_collection'], name="metricsDatasetCollection__dataset_collection", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/dataset_collection'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDatasetCollection__dataset_collection, domain=None, range=Optional[Union[Union[dict, MetricsDataset], list[Union[dict, MetricsDataset]]]])

slots.harmonizedMetricsDatasetCollection__dataset_class = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/dataset_class'], name="harmonizedMetricsDatasetCollection__dataset_class", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/dataset_class'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.harmonizedMetricsDatasetCollection__dataset_class, domain=None, range=str)

slots.metricsDataset__microscope = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/microscope'], name="metricsDataset__microscope", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/microscope'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDataset__microscope, domain=None, range=Union[dict, Microscope])

slots.metricsDataset__experimenter = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/experimenter'], name="metricsDataset__experimenter", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/experimenter'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDataset__experimenter, domain=None, range=Optional[Union[dict, Experimenter]])

slots.metricsDataset__acquisition_protocol = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/acquisition_protocol'], name="metricsDataset__acquisition_protocol", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/acquisition_protocol'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.metricsDataset__acquisition_protocol, domain=None, range=Optional[Union[dict, Protocol]])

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

slots.orthogonalImage__source_roi = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/source_roi'], name="orthogonalImage__source_roi", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/source_roi'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.orthogonalImage__source_roi, domain=None, range=Union[dict, Roi])

slots.orthogonalImage__axis = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/axis'], name="orthogonalImage__axis", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/axis'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.orthogonalImage__axis, domain=None, range=Union[str, "PlaneAxisEnum"])

slots.channelSeries__channels = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/channels'], name="channelSeries__channels", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/channels'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.channelSeries__channels, domain=None, range=Union[Union[dict, Channel], list[Union[dict, Channel]]])

slots.timeSeries__time_points_sec = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/time_points_sec'], name="timeSeries__time_points_sec", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/time_points_sec'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.timeSeries__time_points_sec, domain=None, range=Union[float, list[float]])

slots.column__source_reference = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/source_reference'], name="column__source_reference", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/source_reference'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.column__source_reference, domain=None, range=Optional[Union[dict, DataReference]])

slots.column__data_type = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/data_type'], name="column__data_type", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/data_type'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.column__data_type, domain=None, range=str)

slots.column__values = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/values'], name="column__values", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/values'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.column__values, domain=None, range=Optional[Union[str, list[str]]])

slots.roi__points = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/points'], name="roi__points", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/points'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__points, domain=None, range=Optional[Union[Union[dict, Point], list[Union[dict, Point]]]])

slots.roi__lines = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/lines'], name="roi__lines", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/lines'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__lines, domain=None, range=Optional[Union[Union[dict, Line], list[Union[dict, Line]]]])

slots.roi__rectangles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/rectangles'], name="roi__rectangles", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/rectangles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__rectangles, domain=None, range=Optional[Union[Union[dict, Rectangle], list[Union[dict, Rectangle]]]])

slots.roi__ellipses = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/ellipses'], name="roi__ellipses", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/ellipses'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__ellipses, domain=None, range=Optional[Union[Union[dict, Ellipse], list[Union[dict, Ellipse]]]])

slots.roi__polygons = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/polygons'], name="roi__polygons", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/polygons'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__polygons, domain=None, range=Optional[Union[Union[dict, Polygon], list[Union[dict, Polygon]]]])

slots.roi__masks = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/masks'], name="roi__masks", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/masks'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roi__masks, domain=None, range=Optional[Union[Union[dict, Mask], list[Union[dict, Mask]]]])

slots.shape__fill_color = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/fill_color'], name="shape__fill_color", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/fill_color'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape__fill_color, domain=None, range=Optional[Union[dict, Color]])

slots.shape__stroke_color = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/stroke_color'], name="shape__stroke_color", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/stroke_color'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape__stroke_color, domain=None, range=Optional[Union[dict, Color]])

slots.shape__stroke_width = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/stroke_width'], name="shape__stroke_width", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/stroke_width'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.shape__stroke_width, domain=None, range=Optional[int])

slots.line__x1 = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/x1'], name="line__x1", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/x1'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.line__x1, domain=None, range=float)

slots.line__y1 = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/y1'], name="line__y1", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/y1'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.line__y1, domain=None, range=float)

slots.line__x2 = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/x2'], name="line__x2", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/x2'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.line__x2, domain=None, range=float)

slots.line__y2 = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/y2'], name="line__y2", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/y2'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.line__y2, domain=None, range=float)

slots.polygon__vertexes = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/vertexes'], name="polygon__vertexes", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/vertexes'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.polygon__vertexes, domain=None, range=Union[Union[dict, Vertex], list[Union[dict, Vertex]]])

slots.polygon__is_open = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/is_open'], name="polygon__is_open", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/is_open'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.polygon__is_open, domain=None, range=Union[bool, Bool])

slots.mask__mask = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/mask'], name="mask__mask", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/mask'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.mask__mask, domain=None, range=Optional[Union[dict, ImageMask]])

slots.color__r = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/r'], name="color__r", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/r'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.color__r, domain=None, range=int)

slots.color__g = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/g'], name="color__g", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/g'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.color__g, domain=None, range=int)

slots.color__b = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/b'], name="color__b", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/b'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.color__b, domain=None, range=int)

slots.color__alpha = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/alpha'], name="color__alpha", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/alpha'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.color__alpha, domain=None, range=Optional[int])

slots.profilesIntensity__intensity_profiles_table = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/intensity_profiles_table'], name="profilesIntensity__intensity_profiles_table", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/intensity_profiles_table'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.profilesIntensity__intensity_profiles_table, domain=None, range=Optional[Union[dict, Table]])

slots.roiMeasurements__measurements_table = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/measurements_table'], name="roiMeasurements__measurements_table", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/measurements_table'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.roiMeasurements__measurements_table, domain=None, range=Optional[Union[dict, Table]])

slots.table__columns = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/columns'], name="table__columns", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/columns'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.table__columns, domain=None, range=Union[Union[dict, Column], list[Union[dict, Column]]])

slots.fieldIlluminationOutput__roi_profiles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_profiles'], name="fieldIlluminationOutput__roi_profiles", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_profiles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_profiles, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.fieldIlluminationOutput__roi_corners = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_corners'], name="fieldIlluminationOutput__roi_corners", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_corners'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_corners, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.fieldIlluminationOutput__roi_centers_of_mass = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_centers_of_mass'], name="fieldIlluminationOutput__roi_centers_of_mass", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_centers_of_mass'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_centers_of_mass, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.fieldIlluminationOutput__roi_centers_geometric = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_centers_geometric'], name="fieldIlluminationOutput__roi_centers_geometric", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_centers_geometric'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_centers_geometric, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.fieldIlluminationOutput__roi_centers_fitted = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_centers_fitted'], name="fieldIlluminationOutput__roi_centers_fitted", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_centers_fitted'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_centers_fitted, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.fieldIlluminationOutput__roi_centers_max_intensity = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_centers_max_intensity'], name="fieldIlluminationOutput__roi_centers_max_intensity", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_centers_max_intensity'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_centers_max_intensity, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.fieldIlluminationOutput__roi_center_region = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/field_illumination/roi_center_region'], name="fieldIlluminationOutput__roi_center_region", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/field_illumination/roi_center_region'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fieldIlluminationOutput__roi_center_region, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_z_fit_airy_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_z_fit_airy_quality'], name="pSFBeadsOutput__considered_bead_centers_z_fit_airy_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_z_fit_airy_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_z_fit_airy_quality, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_y_fit_airy_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_y_fit_airy_quality'], name="pSFBeadsOutput__considered_bead_centers_y_fit_airy_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_y_fit_airy_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_y_fit_airy_quality, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_x_fit_airy_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_x_fit_airy_quality'], name="pSFBeadsOutput__considered_bead_centers_x_fit_airy_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_x_fit_airy_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_x_fit_airy_quality, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_z_fit_gaussian_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_z_fit_gaussian_quality'], name="pSFBeadsOutput__considered_bead_centers_z_fit_gaussian_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_z_fit_gaussian_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_z_fit_gaussian_quality, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_y_fit_gaussian_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_y_fit_gaussian_quality'], name="pSFBeadsOutput__considered_bead_centers_y_fit_gaussian_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_y_fit_gaussian_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_y_fit_gaussian_quality, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__considered_bead_centers_x_fit_gaussian_quality = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/considered_bead_centers_x_fit_gaussian_quality'], name="pSFBeadsOutput__considered_bead_centers_x_fit_gaussian_quality", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/considered_bead_centers_x_fit_gaussian_quality'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__considered_bead_centers_x_fit_gaussian_quality, domain=None, range=Optional[Union[Union[dict, Roi], list[Union[dict, Roi]]]])

slots.pSFBeadsOutput__bead_profiles_z = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/bead_profiles_z'], name="pSFBeadsOutput__bead_profiles_z", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/bead_profiles_z'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__bead_profiles_z, domain=None, range=Optional[Union[dict, Table]])

slots.pSFBeadsOutput__bead_profiles_y = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/bead_profiles_y'], name="pSFBeadsOutput__bead_profiles_y", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/bead_profiles_y'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__bead_profiles_y, domain=None, range=Optional[Union[dict, Table]])

slots.pSFBeadsOutput__bead_profiles_x = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/bead_profiles_x'], name="pSFBeadsOutput__bead_profiles_x", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/bead_profiles_x'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__bead_profiles_x, domain=None, range=Optional[Union[dict, Table]])

slots.pSFBeadsOutput__average_bead = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/psf_beads/average_bead'], name="pSFBeadsOutput__average_bead", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/psf_beads/average_bead'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.pSFBeadsOutput__average_bead, domain=None, range=Optional[Union[dict, Image]])

slots.powerMeter__manufacturer = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/manufacturer'], name="powerMeter__manufacturer", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/manufacturer'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.powerMeter__manufacturer, domain=None, range=Optional[str])

slots.powerMeter__model = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/light_source_power/model'], name="powerMeter__model", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/light_source_power/model'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.powerMeter__model, domain=None, range=Optional[str])

slots.userExperimentOutput__orthogonal_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/orthogonal_images'], name="userExperimentOutput__orthogonal_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/orthogonal_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.userExperimentOutput__orthogonal_images, domain=None, range=Optional[Union[Union[dict, OrthogonalImage], list[Union[dict, OrthogonalImage]]]])

slots.userExperimentOutput__fft_images = Slot(uri=MICROSCOPEMETRICS_SCHEMA['analyses/user_experiment/fft_images'], name="userExperimentOutput__fft_images", curie=MICROSCOPEMETRICS_SCHEMA.curie('analyses/user_experiment/fft_images'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.userExperimentOutput__fft_images, domain=None, range=Optional[Union[Union[dict, Image], list[Union[dict, Image]]]])

slots.fLuorescentBeads__bead_diameter_micron = Slot(uri=MICROSCOPEMETRICS_SCHEMA['samples/beads/bead_diameter_micron'], name="fLuorescentBeads__bead_diameter_micron", curie=MICROSCOPEMETRICS_SCHEMA.curie('samples/beads/bead_diameter_micron'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fLuorescentBeads__bead_diameter_micron, domain=None, range=float)

slots.fLuorescentBeads__excitation_wavelengths_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['samples/beads/excitation_wavelengths_nm'], name="fLuorescentBeads__excitation_wavelengths_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('samples/beads/excitation_wavelengths_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fLuorescentBeads__excitation_wavelengths_nm, domain=None, range=Union[float, list[float]])

slots.fLuorescentBeads__emission_wavelengths_nm = Slot(uri=MICROSCOPEMETRICS_SCHEMA['samples/beads/emission_wavelengths_nm'], name="fLuorescentBeads__emission_wavelengths_nm", curie=MICROSCOPEMETRICS_SCHEMA.curie('samples/beads/emission_wavelengths_nm'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.fLuorescentBeads__emission_wavelengths_nm, domain=None, range=Union[float, list[float]])

slots.FieldIlluminationDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="FieldIlluminationDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationDataset_input_data, domain=FieldIlluminationDataset, range=Union[dict, "FieldIlluminationInputData"])

slots.FieldIlluminationDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="FieldIlluminationDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationDataset_input_parameters, domain=FieldIlluminationDataset, range=Optional[Union[dict, "FieldIlluminationInputParameters"]])

slots.FieldIlluminationDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="FieldIlluminationDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationDataset_output, domain=FieldIlluminationDataset, range=Optional[Union[dict, "FieldIlluminationOutput"]])

slots.FieldIlluminationDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="FieldIlluminationDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationDataset_sample, domain=FieldIlluminationDataset, range=Optional[Union[dict, "HomogeneousField"]])

slots.FieldIlluminationInputParameters_saturation_threshold = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/saturation_threshold'], name="FieldIlluminationInputParameters_saturation_threshold", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/saturation_threshold'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationInputParameters_saturation_threshold, domain=FieldIlluminationInputParameters, range=float)

slots.FieldIlluminationOutput_intensity_profiles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/intensity_profiles'], name="FieldIlluminationOutput_intensity_profiles", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/intensity_profiles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationOutput_intensity_profiles, domain=FieldIlluminationOutput, range=Optional[Union[Union[dict, Table], list[Union[dict, Table]]]])

slots.FieldIlluminationOutput_key_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/key_measurements'], name="FieldIlluminationOutput_key_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/key_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.FieldIlluminationOutput_key_measurements, domain=FieldIlluminationOutput, range=Union[Union[dict, "FieldIlluminationKeyMeasurement"], list[Union[dict, "FieldIlluminationKeyMeasurement"]]])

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
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PSFBeadsDataset_input_data, domain=PSFBeadsDataset, range=Union[dict, "PSFBeadsInputData"])

slots.PSFBeadsDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="PSFBeadsDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PSFBeadsDataset_input_parameters, domain=PSFBeadsDataset, range=Optional[Union[dict, "PSFBeadsInputParameters"]])

slots.PSFBeadsDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="PSFBeadsDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PSFBeadsDataset_output, domain=PSFBeadsDataset, range=Optional[Union[dict, "PSFBeadsOutput"]])

slots.PSFBeadsDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="PSFBeadsDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PSFBeadsDataset_sample, domain=PSFBeadsDataset, range=Optional[Union[dict, "PSFBeads"]])

slots.PSFBeadsOutput_key_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/key_measurements'], name="PSFBeadsOutput_key_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/key_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PSFBeadsOutput_key_measurements, domain=PSFBeadsOutput, range=Union[Union[dict, "PSFBeadsKeyMeasurement"], list[Union[dict, "PSFBeadsKeyMeasurement"]]])

slots.CoRegistrationDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="CoRegistrationDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CoRegistrationDataset_input_data, domain=CoRegistrationDataset, range=Union[dict, "CoRegistrationInputData"])

slots.CoRegistrationDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="CoRegistrationDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CoRegistrationDataset_input_parameters, domain=CoRegistrationDataset, range=Optional[Union[dict, "CoRegistrationInputParameters"]])

slots.CoRegistrationDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="CoRegistrationDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CoRegistrationDataset_output, domain=CoRegistrationDataset, range=Optional[Union[dict, "CoRegistrationOutput"]])

slots.CoRegistrationDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="CoRegistrationDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CoRegistrationDataset_sample, domain=CoRegistrationDataset, range=Optional[Union[dict, "MultiWavelengthBeads"]])

slots.CoRegistrationOutput_key_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/key_measurements'], name="CoRegistrationOutput_key_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/key_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.CoRegistrationOutput_key_measurements, domain=CoRegistrationOutput, range=Union[Union[dict, "CoRegistrationKeyMeasurement"], list[Union[dict, "CoRegistrationKeyMeasurement"]]])

slots.LightSourcePowerDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="LightSourcePowerDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LightSourcePowerDataset_input_data, domain=LightSourcePowerDataset, range=Union[dict, "LightSourcePowerInputData"])

slots.LightSourcePowerDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="LightSourcePowerDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LightSourcePowerDataset_input_parameters, domain=LightSourcePowerDataset, range=Optional[Union[dict, "LightSourcePowerInputParameters"]])

slots.LightSourcePowerDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="LightSourcePowerDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LightSourcePowerDataset_output, domain=LightSourcePowerDataset, range=Optional[Union[dict, "LightSourcePowerOutput"]])

slots.LightSourcePowerOutput_key_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/key_measurements'], name="LightSourcePowerOutput_key_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/key_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LightSourcePowerOutput_key_measurements, domain=LightSourcePowerOutput, range=Union[Union[dict, "LightSourcePowerKeyMeasurement"], list[Union[dict, "LightSourcePowerKeyMeasurement"]]])

slots.LightSource_name = Slot(uri=MICROSCOPEMETRICS_SCHEMA.name, name="LightSource_name", curie=MICROSCOPEMETRICS_SCHEMA.curie('name'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.LightSource_name, domain=LightSource, range=str)

slots.PowerMeter_name = Slot(uri=MICROSCOPEMETRICS_SCHEMA.name, name="PowerMeter_name", curie=MICROSCOPEMETRICS_SCHEMA.curie('name'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.PowerMeter_name, domain=PowerMeter, range=str)

slots.StageDriftDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="StageDriftDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftDataset_input_data, domain=StageDriftDataset, range=Union[dict, "StageDriftInputData"])

slots.StageDriftDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="StageDriftDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftDataset_input_parameters, domain=StageDriftDataset, range=Optional[Union[dict, "StageDriftInputParameters"]])

slots.StageDriftDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="StageDriftDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftDataset_output, domain=StageDriftDataset, range=Optional[Union[dict, "StageDriftOutput"]])

slots.StageDriftDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="StageDriftDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftDataset_sample, domain=StageDriftDataset, range=Optional[Union[dict, "NonPSFBeads"]])

slots.StageDriftInputParameters_channel_nr = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/channel_nr'], name="StageDriftInputParameters_channel_nr", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/channel_nr'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftInputParameters_channel_nr, domain=StageDriftInputParameters, range=Optional[int])

slots.StageDriftOutput_key_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/key_measurements'], name="StageDriftOutput_key_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/key_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.StageDriftOutput_key_measurements, domain=StageDriftOutput, range=Union[Union[dict, "StageDriftKeyMeasurement"], list[Union[dict, "StageDriftKeyMeasurement"]]])

slots.UserExperimentDataset_input_data = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_data'], name="UserExperimentDataset_input_data", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_data'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentDataset_input_data, domain=UserExperimentDataset, range=Union[dict, "UserExperimentInputData"])

slots.UserExperimentDataset_input_parameters = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/input_parameters'], name="UserExperimentDataset_input_parameters", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/input_parameters'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentDataset_input_parameters, domain=UserExperimentDataset, range=Optional[Union[dict, "UserExperimentInputParameters"]])

slots.UserExperimentDataset_output = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/output'], name="UserExperimentDataset_output", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/output'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentDataset_output, domain=UserExperimentDataset, range=Optional[Union[dict, "UserExperimentOutput"]])

slots.UserExperimentDataset_sample = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/sample'], name="UserExperimentDataset_sample", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/sample'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentDataset_sample, domain=UserExperimentDataset, range=Optional[Union[dict, "UserExperiment"]])

slots.UserExperimentOutput_intensity_profiles = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/intensity_profiles'], name="UserExperimentOutput_intensity_profiles", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/intensity_profiles'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentOutput_intensity_profiles, domain=UserExperimentOutput, range=Optional[Union[Union[dict, Table], list[Union[dict, Table]]]])

slots.UserExperimentOutput_key_measurements = Slot(uri=MICROSCOPEMETRICS_SCHEMA['core/key_measurements'], name="UserExperimentOutput_key_measurements", curie=MICROSCOPEMETRICS_SCHEMA.curie('core/key_measurements'),
                   model_uri=MICROSCOPEMETRICS_SCHEMA.UserExperimentOutput_key_measurements, domain=UserExperimentOutput, range=Union[Union[dict, "UserExperimentKeyMeasurement"], list[Union[dict, "UserExperimentKeyMeasurement"]]])
