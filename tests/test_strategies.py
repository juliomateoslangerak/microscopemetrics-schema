from microscopemetrics_schema.datamodel import microscopemetrics_schema as mm_schema
from hypothesis import given, assume
import pytest
from microscopemetrics_schema.strategies import *
from microscopemetrics_schema.strategies.analyses import *
from microscopemetrics_schema.strategies.samples import *


@given(st_mm_data_reference())
def test_data_reference(data_reference):
    assert isinstance(data_reference, mm_schema.DataReference)


@given(st_mm_metrics_object())
def test_metrics_object(metrics_object):
    assert isinstance(metrics_object, mm_schema.MetricsObject)


@given(st_mm_microscope())
def test_microscope(microscope):
    assert isinstance(microscope, mm_schema.Microscope)


@given(st_mm_experimenter())
def test_experimenter(experimenter):
    assert isinstance(experimenter, mm_schema.Experimenter)


@given(st_mm_protocol())
def test_protocol(protocol):
    assert isinstance(protocol, mm_schema.Protocol)


@given(st_mm_sample())
def test_sample(sample):
    assert isinstance(sample, mm_schema.Sample)


@given(st_mm_comment())
def test_comment(comment):
    assert isinstance(comment, mm_schema.Comment)


@given(st_mm_dataset(processed=st.just(False)))
def test_empty_dataset(dataset):
    assert isinstance(dataset, mm_schema.MetricsDataset)


@given(st_mm_dataset(processed=st.just(True)))
def test_processed_dataset(dataset):
    assert isinstance(dataset, mm_schema.MetricsDataset)
    assert dataset.processed
    assert dataset.output is not None


@given(st_mm_image())
def test_image(image):
    assert isinstance(image, mm_schema.Image)


@given(st_mm_color())
def test_color(color):
    assert isinstance(color, mm_schema.Color)


@given(st_mm_point())
def test_point(point):
    assert isinstance(point, mm_schema.Point)


@given(st_mm_line())
def test_line(line):
    assert isinstance(line, mm_schema.Line)


@given(st_mm_rectangle())
def test_rectangle(rectangle):
    assert isinstance(rectangle, mm_schema.Rectangle)


@given(st_mm_ellipse())
def test_ellipse(ellipse):
    assert isinstance(ellipse, mm_schema.Ellipse)


@given(st_mm_vertex())
def test_vertex(vertex):
    assert isinstance(vertex, mm_schema.Vertex)


@given(st_mm_polygon())
def test_polygon(polygon):
    assert isinstance(polygon, mm_schema.Polygon)


@given(st_mm_shape())
def test_shape(shape):
    assert isinstance(shape, mm_schema.Shape)


@given(st_mm_roi())
def test_roi(roi):
    assert isinstance(roi, mm_schema.Roi)


@given(st_mm_field_illumination_unprocessed_dataset())
def test_field_illumination_unprocessed_dataset(dataset):
    assert isinstance(dataset, mm_schema.FieldIlluminationDataset)
    assert not dataset.processed


@given(st_mm_field_illumination_processed_dataset())
def test_field_illumination_processed_dataset(dataset):
    assert isinstance(dataset, mm_schema.FieldIlluminationDataset)
    assert dataset.processed


@given(st_mm_psf_beads_unprocessed_dataset())
def test_psf_beads_unprocessed_dataset(dataset):
    assert isinstance(dataset, mm_schema.PSFBeadsDataset)
    assert not dataset.processed


@given(st_mm_psf_beads_processed_dataset())
def test_psf_beads_processed_dataset(dataset):
    assert isinstance(dataset, mm_schema.PSFBeadsDataset)
    assert dataset.processed


@given(st_mm_co_registration_unprocessed_dataset())
def test_co_registration_unprocessed_dataset(dataset):
    assert isinstance(dataset, mm_schema.CoRegistrationDataset)
    assert not dataset.processed


@given(st_mm_co_registration_processed_dataset())
def test_co_registration_processed_dataset(dataset):
    assert isinstance(dataset, mm_schema.CoRegistrationDataset)
    assert dataset.processed


@given(st_mm_stage_drift_unprocessed_dataset())
def test_stage_drift_unprocessed_dataset(dataset):
    assert isinstance(dataset, mm_schema.StageDriftDataset)
    assert not dataset.processed


@given(st_mm_stage_drift_processed_dataset())
def test_stage_drift_processed_dataset(dataset):
    assert isinstance(dataset, mm_schema.StageDriftDataset)
    assert dataset.processed


@given(st_mm_light_source_power_unprocessed_dataset())
def test_light_source_power_unprocessed_dataset(dataset):
    assert isinstance(dataset, mm_schema.LightSourcePowerDataset)
    assert not dataset.processed


@given(st_mm_light_source_power_processed_dataset())
def test_light_source_power_processed_dataset(dataset):
    assert isinstance(dataset, mm_schema.LightSourcePowerDataset)
    assert dataset.processed


@pytest.mark.parametrize(
    "strategy, expected_class",
    [
        (st_mm_data_reference(), mm_schema.DataReference),
        (st_mm_metrics_object(), mm_schema.MetricsObject),
        (st_mm_microscope(), mm_schema.Microscope),
        (st_mm_experimenter(), mm_schema.Experimenter),
        (st_mm_protocol(), mm_schema.Protocol),
        (st_mm_sample(), mm_schema.Sample),
        (st_mm_comment(), mm_schema.Comment),
        (st_mm_measurement(), mm_schema.Measurement),
        (st_mm_output(), mm_schema.MetricsOutput),
        (st_mm_image(), mm_schema.Image),
        (st_mm_color(), mm_schema.Color),
        (st_mm_vertex(), mm_schema.Vertex),
        (st_mm_point(), mm_schema.Point),
        (st_mm_line(), mm_schema.Line),
        (st_mm_rectangle(), mm_schema.Rectangle),
        (st_mm_ellipse(), mm_schema.Ellipse),
        (st_mm_polygon(), mm_schema.Polygon),
        (st_mm_roi(), mm_schema.Roi),
        (st_mm_co_registration_input_parameters(), mm_schema.CoRegistrationInputParameters),
        (st_mm_co_registration_measurement_series(), mm_schema.CoRegistrationMeasurement),
        (st_mm_co_registration_output(), mm_schema.CoRegistrationOutput),
        (st_mm_field_illumination_input_parameters(), mm_schema.FieldIlluminationInputParameters),
        (st_mm_light_source(), mm_schema.LightSource),
        (st_mm_power_meter(), mm_schema.PowerMeter),
        (st_mm_light_source_power_input_parameters(), mm_schema.LightSourcePowerInputParameters),
        (st_mm_light_source_power_measurement_series(), mm_schema.LightSourcePowerMeasurement),
        (st_mm_light_source_power_output(), mm_schema.LightSourcePowerOutput),
        (st_mm_multi_wavelength_beads_sample(), mm_schema.MultiWavelengthBeads),
        (st_mm_psf_beads_sample(), mm_schema.PSFBeads),
        (st_mm_non_psf_beads_sample(), mm_schema.NonPSFBeads),
    ],
)
@given(data=st.data())
def test_strategy_returns_expected_class(strategy, expected_class, data):
    obj = data.draw(strategy)
    assert isinstance(obj, expected_class)


# class TestUserExperimentSchemaElements(unittest.TestCase):
#     """Test the strategies for the UserExperiment schema elements."""
#
#     @given(st_mm_user_experiment_unprocessed_dataset())
#     def test_user_experiment_unprocessed_dataset(self, dataset):
#         self.assertIsInstance(dataset, mm_schema.UserExperimentDataset)
#         self.assertFalse(dataset.processed)
#
#     @given(st_mm_user_experiment_processed_dataset())
#     def test_user_experiment_processed_dataset(self, dataset):
#         self.assertIsInstance(dataset, mm_schema.UserExperimentDataset)
#         self.assertTrue(dataset.processed)
