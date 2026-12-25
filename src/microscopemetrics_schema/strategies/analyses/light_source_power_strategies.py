from hypothesis import strategies as st
from microscopemetrics_schema.datamodel import microscopemetrics_schema as mm_schema
from microscopemetrics_schema.strategies import (
    st_mm_metrics_object,
    st_mm_dataset,
    st_mm_measurement,
    st_mm_output,
)


# Light Source Power
@st.composite
def st_mm_light_source(
    draw,
    wavelength=st.floats(min_value=350.0, max_value=800.0),
) -> mm_schema.LightSource:
    wavelength = draw(wavelength)
    return mm_schema.LightSource(
        name=f"My Light Source at {wavelength}nm",
        description=f"Description of light source at {wavelength}nm",
        wavelength_nm=wavelength,
    )


@st.composite
def st_mm_power_meter(
    draw,
    manufacturer=st.text(min_size=1, max_size=32),
    model=st.text(min_size=1, max_size=32),
) -> mm_schema.PowerMeter:
    model = draw(model)
    return mm_schema.PowerMeter(
        name=f"My power meter {model}",
        description=f"Description of power meter {model}",
        manufacturer=draw(manufacturer),
        model=model,
    )


@st.composite
def st_mm_light_source_power_measurement(
    draw,
    measurement_datetime=st.datetimes(),
    light_source=st_mm_light_source(),
    power_meter=st_mm_power_meter(),
    measuring_location=st.sampled_from(
        [
            "source_exit",
            "fiber_exit",
            "objective_backfocal",
            "objective_exit",
            "objective_focal",
            "other",
        ]
    ),
    power_set_point=st.floats(min_value=0.0, max_value=1.0),
    power_mw=st.floats(min_value=0.0, max_value=100.0),
    integration_time_seconds=st.floats(min_value=0.0, max_value=0.5),
) -> mm_schema.PowerMeasurement:
    return mm_schema.PowerMeasurement(
        measurement_datetime=draw(measurement_datetime),
        light_source=draw(light_source).name,
        power_meter=draw(power_meter).name,
        measuring_location=draw(measuring_location),
        power_set_point=draw(power_set_point),
        power_mw=draw(power_mw),
        integration_time_seconds=draw(integration_time_seconds),
    )


@st.composite
def st_mm_light_source_power_input_data(
    draw,
    light_source_power_measurements=st.lists(st_mm_light_source_power_measurement(), min_size=1, max_size=5),
) -> mm_schema.LightSourcePowerInputData:
    return mm_schema.LightSourcePowerInputData(
        power_measurements=draw(light_source_power_measurements),
    )


@st.composite
def st_mm_light_source_power_input_parameters(
    draw,
    linearity_required_measurements=st.integers(min_value=5, max_value=20),
    short_term_stability_measurement_interval_seconds=st.floats(min_value=1.0, max_value=2.0),
    short_term_stability_required_measurements=st.integers(min_value=3, max_value=20),
    short_term_stability_required_integration_time_seconds=st.floats(min_value=0.01, max_value=0.1),
    long_term_stability_measurement_interval_seconds=st.floats(min_value=10, max_value=60.0),
    long_term_stability_required_measurements=st.integers(min_value=10, max_value=200),
    long_term_stability_required_integration_time_seconds=st.floats(min_value=0.1, max_value=1.0),
) -> mm_schema.LightSourcePowerInputParameters:
    return mm_schema.LightSourcePowerInputParameters(
        linearity_required_measurements=draw(linearity_required_measurements),
        short_term_stability_measurement_interval_seconds=draw(short_term_stability_measurement_interval_seconds),
        short_term_stability_required_measurements=draw(short_term_stability_required_measurements),
        short_term_stability_required_integration_time_seconds=draw(short_term_stability_required_integration_time_seconds),
        long_term_stability_measurement_interval_seconds=draw(long_term_stability_measurement_interval_seconds),
        long_term_stability_required_measurements=draw(long_term_stability_required_measurements),
        long_term_stability_required_integration_time_seconds=draw(long_term_stability_required_integration_time_seconds),
    )


@st.composite
def st_mm_light_source_power_measurement_series(
    draw,
    measuring_instrument=st.text(alphabet=st.characters(codec="latin-1"), min_size=1, max_size=32),
    measured_device=st.text(alphabet=st.characters(codec="latin-1"), min_size=1, max_size=32),
    measuring_location=st.just("objective_focal"),
    measurements=st.lists(st_mm_measurement(), min_size=1, max_size=3),
) -> mm_schema.LightSourcePowerMeasurement:
    return mm_schema.LightSourcePowerMeasurement(
        measuring_instrument=draw(measuring_instrument),
        measured_device=draw(measured_device),
        measuring_location=draw(measuring_location),
        measurements=draw(measurements),
    )


@st.composite
def st_mm_light_source_power_output(
    draw,
    output=st_mm_output(
        processing_entity=st.just("LightSourcePowerAnalysis"),
    ),
    measurements=st.lists(st_mm_light_source_power_measurement_series(), min_size=1, max_size=1),
) -> mm_schema.LightSourcePowerOutput:
    mm_output = draw(output)
    return mm_schema.LightSourcePowerOutput(
        processing_application=mm_output.processing_application,
        processing_version=mm_output.processing_version,
        processing_entity=mm_output.processing_entity,
        processing_datetime=mm_output.processing_datetime,
        measurements=draw(measurements),
        processing_log=mm_output.processing_log,
        warnings=mm_output.warnings,
        errors=mm_output.errors,
        comment=mm_output.comment,
    )


@st.composite
def st_mm_light_source_power_unprocessed_dataset(
    draw,
    processed=st.just(False),
    input_data=st_mm_light_source_power_input_data(),
    input_parameters=st_mm_light_source_power_input_parameters(),
) -> mm_schema.LightSourcePowerDataset:
    input_parameters = draw(input_parameters)
    return draw(
        st_mm_dataset(
            target_class=mm_schema.LightSourcePowerDataset,
            processed=processed,
            input_data=input_data,
            input_parameters=input_parameters,
        )
    )


@st.composite
def st_mm_light_source_power_processed_dataset(
    draw,
    processed=st.just(True),
    input_data=st_mm_light_source_power_input_data(),
    input_parameters=st_mm_light_source_power_input_parameters(),
    output=st_mm_light_source_power_output(),
) -> mm_schema.LightSourcePowerDataset:
    input_parameters = draw(input_parameters)
    return draw(
        st_mm_dataset(
            target_class=mm_schema.LightSourcePowerDataset,
            processed=processed,
            input_data=input_data,
            input_parameters=input_parameters,
            output=output,
        )
    )
