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
    st_mm_psf_beads_sample,
)


@st.composite
def st_mm_psf_beads_input_data(
    draw,
    psf_beads_images=st.lists(st_mm_image(), min_size=1, max_size=3, unique_by=lambda image: image.name),
) -> mm_schema.PSFBeadsInputData:
    return mm_schema.PSFBeadsInputData(
        psf_beads_images=draw(psf_beads_images),
    )


@st.composite
def st_mm_psf_beads_input_parameters(
    draw,
    min_lateral_distance_px=st.just(20.0),
    min_axial_distance_px=st.just(20.0),
    sigma_min=st.just(1.0),
    sigma_max=st.just(5.0),
    snr_threshold=st.just(10.0),
    fitting_airy_r2_threshold=st.just(0.5),
    fitting_gaussian_r2_threshold=st.just(0.95),
    intensity_robust_z_score_threshold=st.just(2.0),
    bit_depth=st.sampled_from([8, 12, 16]),
    saturation_threshold=st.just(0.01),
) -> mm_schema.PSFBeadsInputParameters:
    return mm_schema.PSFBeadsInputParameters(
        min_lateral_distance_px=draw(min_lateral_distance_px),
        min_axial_distance_px=draw(min_axial_distance_px),
        sigma_min=draw(sigma_min),
        sigma_max=draw(sigma_max),
        snr_threshold=draw(snr_threshold),
        fitting_airy_r2_threshold=draw(fitting_airy_r2_threshold),
        fitting_gaussian_r2_threshold=draw(fitting_gaussian_r2_threshold),
        intensity_robust_z_score_threshold=draw(intensity_robust_z_score_threshold),
        bit_depth=draw(bit_depth),
        saturation_threshold=draw(saturation_threshold),
    )


@st.composite
def st_mm_psf_beads_measurement_series(
    draw,
    channel_name=st.just("channel_0"),
    channel_nr=st.just(0),
    ex_wavelength=st.just(488),
    em_wavelength=st.just(520),
    measurements=st.lists(st_mm_measurement(), min_size=1, max_size=3),
) -> mm_schema.PSFBeadsMeasurement:
    return mm_schema.PSFBeadsMeasurement(
        channel_name=draw(channel_name),
        channel_nr=draw(channel_nr),
        ex_wavelength=draw(ex_wavelength),
        em_wavelength=draw(em_wavelength),
        measurements=draw(measurements),
    )


@st.composite
def st_mm_psf_beads_output(
    draw,
    output=st_mm_output(
        processing_entity=st.just("PSFBeadsAnalysis"),
    ),
    measurements=st.lists(st_mm_psf_beads_measurement_series(), min_size=1, max_size=1),
    analyzed_bead_centers=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    considered_bead_centers_lateral_edge=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    considered_bead_centers_self_proximity=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    considered_bead_centers_axial_edge=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    considered_bead_centers_outlier=st.lists(st_mm_roi(), max_size=3, unique_by=lambda roi: roi.name),
    bead_properties=st.text(min_size=1, max_size=32),
) -> mm_schema.PSFBeadsOutput:
    mm_output = draw(output)
    return mm_schema.PSFBeadsOutput(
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
        processing_log=mm_output.processing_log,
        warnings=mm_output.warnings,
        errors=mm_output.errors,
        comment=mm_output.comment,
    )


@st.composite
def st_mm_psf_beads_unprocessed_dataset(
    draw,
    processed=st.just(False),
    input_data=st_mm_psf_beads_input_data(),
    sample=st_mm_psf_beads_sample(),
    input_parameters=st_mm_psf_beads_input_parameters(),
) -> mm_schema.PSFBeadsDataset:
    sample = draw(sample)
    input_parameters = draw(input_parameters)
    return draw(
        st_mm_dataset(
            target_class=mm_schema.PSFBeadsDataset,
            processed=processed,
            input_data=input_data,
            sample=sample,
            input_parameters=input_parameters,
        )
    )


@st.composite
def st_mm_psf_beads_processed_dataset(
    draw,
    processed=st.just(True),
    input_data=st_mm_psf_beads_input_data(),
    output=st_mm_psf_beads_output(),
    sample=st_mm_psf_beads_sample(),
    input_parameters=st_mm_psf_beads_input_parameters(),
) -> mm_schema.PSFBeadsDataset:
    sample = draw(sample)
    input_parameters = draw(input_parameters)
    return draw(
        st_mm_dataset(
            target_class=mm_schema.PSFBeadsDataset,
            processed=processed,
            input_data=input_data,
            output=output,
            sample=sample,
            input_parameters=input_parameters,
        )
    )
