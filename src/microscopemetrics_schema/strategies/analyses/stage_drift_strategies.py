from hypothesis import strategies as st
from microscopemetrics_schema.datamodel import microscopemetrics_schema as mm_schema
from microscopemetrics_schema.strategies import (
    st_mm_image,
    st_mm_dataset,
    st_mm_measurement,
    st_mm_output,
    st_mm_roi,
    st_mm_rectangle,
)
from microscopemetrics_schema.strategies.samples.fluorescent_beads_strategies import (
    st_mm_non_psf_beads_sample,
)


@st.composite
def st_mm_stage_drift_input_data(
    draw,
    beads_images=st.lists(st_mm_image(), min_size=1, max_size=3),
    analysis_rois=st.lists(
        st_mm_roi(
            shapes=st.lists(
                st_mm_rectangle(), min_size=1, max_size=1, unique_by=lambda shape: shape.name
            ),
        ),
        min_size=1, max_size=3
    ),
) -> mm_schema.StageDriftInputData:
    return mm_schema.StageDriftInputData(
        beads_images=draw(beads_images),
        analysis_rois=draw(analysis_rois),
    )


@st.composite
def st_mm_stage_drift_input_parameters(
    draw,
    channel_nr=st.just(0),
    reference_frame_nr=st.just(0),
    saturation_threshold=st.just(0.01),
    snr_threshold=st.just(10.0),
    bit_depth=st.sampled_from([8, 12, 16]),
) -> mm_schema.StageDriftInputParameters:
    return mm_schema.StageDriftInputParameters(
        channel_nr=draw(channel_nr),
        reference_frame_nr=draw(reference_frame_nr),
        saturation_threshold=draw(saturation_threshold),
        snr_threshold=draw(snr_threshold),
        bit_depth=draw(bit_depth),
    )


@st.composite
def st_mm_stage_drift_measurement_series(
    draw,
    measurements=st.lists(st_mm_measurement(), min_size=1, max_size=3),
) -> mm_schema.StageDriftMeasurement:
    return mm_schema.StageDriftMeasurement(
        measurements=draw(measurements),
    )


@st.composite
def st_mm_stage_drift_output(
    draw,
    output=st_mm_output(
        processing_entity=st.just("StageDriftAnalysis"),
    ),
    measurements=st.lists(st_mm_stage_drift_measurement_series(), min_size=1, max_size=1),
    image_properties=st.text(min_size=1, max_size=32),
) -> mm_schema.StageDriftOutput:
    mm_output = draw(output)
    return mm_schema.StageDriftOutput(
        processing_application=mm_output.processing_application,
        processing_version=mm_output.processing_version,
        processing_entity=mm_output.processing_entity,
        processing_datetime=mm_output.processing_datetime,
        measurements=draw(measurements),
        image_properties=draw(image_properties),
        processing_log=mm_output.processing_log,
        warnings=mm_output.warnings,
        errors=mm_output.errors,
        comment=mm_output.comment,
    )


@st.composite
def st_mm_stage_drift_unprocessed_dataset(
    draw,
    processed=st.just(False),
    input_data=st_mm_stage_drift_input_data(),
    sample=st_mm_non_psf_beads_sample(),
    input_parameters=st_mm_stage_drift_input_parameters(),
) -> mm_schema.StageDriftDataset:
    sample = draw(sample)
    input_parameters = draw(input_parameters)
    return draw(
        st_mm_dataset(
            target_class=mm_schema.StageDriftDataset,
            processed=processed,
            input_data=input_data,
            sample=sample,
            input_parameters=input_parameters,
        )
    )


@st.composite
def st_mm_stage_drift_processed_dataset(
    draw,
    processed=st.just(True),
    input_data=st_mm_stage_drift_input_data(),
    output=st_mm_stage_drift_output(),
    sample=st_mm_non_psf_beads_sample(),
    input_parameters=st_mm_stage_drift_input_parameters(),
) -> mm_schema.StageDriftDataset:
    sample = draw(sample)
    input_parameters = draw(input_parameters)
    return draw(
        st_mm_dataset(
            target_class=mm_schema.StageDriftDataset,
            processed=processed,
            input_data=input_data,
            output=output,
            sample=sample,
            input_parameters=input_parameters,
        )
    )
