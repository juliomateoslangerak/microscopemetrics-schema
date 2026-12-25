from hypothesis import strategies as st
from microscopemetrics_schema.datamodel import microscopemetrics_schema as mm_schema
from microscopemetrics_schema.strategies import (
    st_mm_image,
    st_mm_dataset,
    st_mm_measurement,
    st_mm_output,
    st_mm_roi,
)
from microscopemetrics_schema.strategies.samples.fluorescent_beads_strategies import (
    st_mm_multi_wavelength_beads_sample,
)


@st.composite
def st_mm_co_registration_input_data(
    draw,
    multiwavelength_beads_images=st.lists(st_mm_image(), min_size=1, max_size=3, unique_by=lambda image: image.name),
) -> mm_schema.CoRegistrationInputData:
    return mm_schema.CoRegistrationInputData(
        multiwavelength_beads_images=draw(multiwavelength_beads_images),
    )


@st.composite
def st_mm_co_registration_input_parameters(
    draw,
    reference_channel_nr=st.just(0),
    saturation_threshold=st.just(0.01),
    min_lateral_distance_px=st.floats(min_value=15.0, max_value=25.0),
    min_axial_distance_px=st.floats(min_value=15.0, max_value=25.0),
    sigma_min=st.floats(min_value=1.0, max_value=1.2),
    sigma_max=st.floats(min_value=3.0, max_value=5.0),
    snr_threshold=st.just(10.0),
    fitting_gaussian_r2_threshold=st.just(0.95),
    robust_z_score_threshold=st.just(2.0),
    bit_depth=st.sampled_from([8, 12, 16]),
) -> mm_schema.CoRegistrationInputParameters:
    return mm_schema.CoRegistrationInputParameters(
        saturation_threshold=draw(saturation_threshold),
        min_lateral_distance_px=draw(min_lateral_distance_px),
        min_axial_distance_px=draw(min_axial_distance_px),
        sigma_min=draw(sigma_min),
        sigma_max=draw(sigma_max),
        snr_threshold=draw(snr_threshold),
        fitting_gaussian_r2_threshold=draw(fitting_gaussian_r2_threshold),
        robust_z_score_threshold=draw(robust_z_score_threshold),
        reference_channel_nr=draw(reference_channel_nr),
        bit_depth=draw(bit_depth),
    )


@st.composite
def st_mm_co_registration_measurement_series(
    draw,
    channel_name=st.just("channel_1"),
    channel_nr=st.just(1),
    ex_wavelength=st.just(488),
    em_wavelength=st.just(520),
    measurements=st.lists(st_mm_measurement(), min_size=1, max_size=3),
) -> mm_schema.CoRegistrationMeasurement:
    return mm_schema.CoRegistrationMeasurement(
        channel_name=draw(channel_name),
        channel_nr=draw(channel_nr),
        ex_wavelength=draw(ex_wavelength),
        em_wavelength=draw(em_wavelength),
        measurements=draw(measurements),
    )


@st.composite
def st_mm_co_registration_output(
    draw,
    output=st_mm_output(
        processing_entity=st.just("CoRegistrationAnalysis"),
    ),
    measurements=st.lists(st_mm_co_registration_measurement_series(), min_size=1, max_size=3),
    analyzed_bead_centers=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    considered_bead_centers_lateral_edge=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    considered_bead_centers_self_proximity=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    considered_bead_centers_axial_edge=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    considered_bead_centers_outlier=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    bead_properties=st.text(min_size=1, max_size=32),
    image_properties=st.text(min_size=1, max_size=32),
) -> mm_schema.CoRegistrationOutput:
    mm_output = draw(output)
    return mm_schema.CoRegistrationOutput(
        processing_application=mm_output.processing_application,
        processing_version=mm_output.processing_version,
        processing_entity=mm_output.processing_entity,
        processing_datetime=mm_output.processing_datetime,
        measurements=draw(measurements),
        analyzed_bead_centers=draw(analyzed_bead_centers),
        considered_bead_centers_lateral_edge=draw(considered_bead_centers_lateral_edge),
        considered_bead_centers_self_proximity=draw(considered_bead_centers_self_proximity),
        considered_bead_centers_axial_edge=draw(considered_bead_centers_axial_edge),
        considered_bead_centers_outlier=draw(considered_bead_centers_outlier),
        bead_properties=draw(bead_properties),
        image_properties=draw(image_properties),
        processing_log=mm_output.processing_log,
        warnings=mm_output.warnings,
        errors=mm_output.errors,
        comment=mm_output.comment,
    )


@st.composite
def st_mm_co_registration_unprocessed_dataset(
    draw,
    processed=st.just(False),
    input_data=st_mm_co_registration_input_data(),
    sample=st_mm_multi_wavelength_beads_sample(),
    input_parameters=st_mm_co_registration_input_parameters(),
) -> mm_schema.CoRegistrationDataset:
    sample = draw(sample)
    input_parameters = draw(input_parameters)
    return draw(
        st_mm_dataset(
            target_class=mm_schema.CoRegistrationDataset,
            processed=processed,
            input_data=input_data,
            sample=sample,
            input_parameters=input_parameters,
        )
    )


@st.composite
def st_mm_co_registration_processed_dataset(
    draw,
    processed=st.just(True),
    input_data=st_mm_co_registration_input_data(),
    output=st_mm_co_registration_output(),
    sample=st_mm_multi_wavelength_beads_sample(),
    input_parameters=st_mm_co_registration_input_parameters(),
) -> mm_schema.CoRegistrationDataset:
    sample = draw(sample)
    input_parameters = draw(input_parameters)
    return draw(
        st_mm_dataset(
            target_class=mm_schema.CoRegistrationDataset,
            processed=processed,
            input_data=input_data,
            output=output,
            sample=sample,
            input_parameters=input_parameters,
        )
    )
