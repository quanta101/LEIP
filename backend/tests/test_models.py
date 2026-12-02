
from decimal import Decimal
from app.models import (
    Base,
    Dataset,
    DatasetRelease,
    Dimension,
    DimensionMember,
    Indicator,
    Observation,
    ObservationDimension,
    Source,
)
from datetime import date

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models import Base, Dataset, DatasetRelease, Source


def create_test_engine():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    return engine


def test_source_table_is_registered():
    assert "sources" in Base.metadata.tables


def test_dataset_table_is_registered():
    assert "datasets" in Base.metadata.tables


def test_dataset_release_table_is_registered():
    assert "dataset_releases" in Base.metadata.tables


def test_source_columns_exist():
    expected_columns = {
        "id",
        "name",
        "abbreviation",
        "website_url",
        "description",
        "created_at",
        "updated_at",
    }

    assert set(Source.__table__.columns.keys()) == expected_columns


def test_source_can_be_saved_and_retrieved():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(
            name="Bureau of Statistics",
            abbreviation="BOS",
            website_url="https://www.bos.gov.ls",
        )

        session.add(source)
        session.commit()

        saved_source = session.get(Source, source.id)

        assert saved_source.name == "Bureau of Statistics"
        assert saved_source.abbreviation == "BOS"

    engine.dispose()


def test_source_name_is_required():
    assert Source.__table__.columns["name"].nullable is False


def test_source_name_is_unique():
    assert Source.__table__.columns["name"].unique is True


def test_dataset_can_be_linked_to_source():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(
            name="Bureau of Statistics",
            abbreviation="BOS",
        )

        dataset = Dataset(
            code="GDP-QUARTERLY",
            name="Quarterly National Accounts",
            frequency="Quarterly",
            source=source,
        )

        session.add(dataset)
        session.commit()

        assert dataset.source.name == "Bureau of Statistics"
        assert dataset.source_id == source.id

    engine.dispose()


def test_source_can_retrieve_its_datasets():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(
            name="Bureau of Statistics",
            abbreviation="BOS",
        )

        dataset = Dataset(
            code="CPI-MONTHLY",
            name="Consumer Price Index",
            frequency="Monthly",
        )

        source.datasets.append(dataset)

        session.add(source)
        session.commit()

        assert len(source.datasets) == 1
        assert source.datasets[0].code == "CPI-MONTHLY"

    engine.dispose()


def test_dataset_code_is_unique():
    assert Dataset.__table__.columns["code"].unique is True


def test_dataset_requires_a_source():
    assert Dataset.__table__.columns["source_id"].nullable is False


def test_dataset_can_have_multiple_releases():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(
            name="Bureau of Statistics",
            abbreviation="BOS",
        )

        dataset = Dataset(
            code="GDP-QUARTERLY",
            name="Quarterly National Accounts",
            source=source,
        )

        release_one = DatasetRelease(
            release_code="GDP-2026-Q1-V1",
            release_date=date(2026, 6, 30),
            status="validated",
            notes="Original publication.",
        )

        release_two = DatasetRelease(
            release_code="GDP-2026-Q1-V2",
            release_date=date(2026, 9, 30),
            status="validated",
            notes="Revised publication.",
        )

        dataset.releases.extend([release_one, release_two])

        session.add(dataset)
        session.commit()

        assert len(dataset.releases) == 2
        assert dataset.releases[0].release_code == "GDP-2026-Q1-V1"
        assert dataset.releases[1].release_code == "GDP-2026-Q1-V2"

        assert dataset.releases[0].id != dataset.releases[1].id

    engine.dispose()


def test_release_can_retrieve_its_dataset():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(
            name="Bureau of Statistics",
            abbreviation="BOS",
        )

        dataset = Dataset(
            code="CPI-MONTHLY",
            name="Consumer Price Index",
            source=source,
        )

        release = DatasetRelease(
            release_code="CPI-2026-10",
            status="validated",
            dataset=dataset,
        )

        session.add(release)
        session.commit()

        assert release.dataset.code == "CPI-MONTHLY"

    engine.dispose()


def test_release_code_is_required():
    assert DatasetRelease.__table__.columns["release_code"].nullable is False


def test_release_requires_a_dataset():
    assert DatasetRelease.__table__.columns["dataset_id"].nullable is False


def test_release_status_has_default():
    assert DatasetRelease.__table__.columns["status"].default.arg == "acquired"


def test_release_stores_source_file_checksum():
    assert "source_file_checksum" in DatasetRelease.__table__.columns


def test_indicator_table_is_registered():
    assert "indicators" in Base.metadata.tables


def test_indicator_columns_exist():
    expected_columns = {
        "id",
        "code",
        "name",
        "description",
        "default_unit",
        "indicator_type",
        "is_active",
        "created_at",
        "updated_at",
    }

    actual_columns = set(Indicator.__table__.columns.keys())

    assert actual_columns == expected_columns


def test_indicator_can_be_saved_and_retrieved():
    engine = create_test_engine()

    with Session(engine) as session:
        indicator = Indicator(
            code="GDP_REAL",
            name="Real Gross Domestic Product",
            description="GDP measured at constant prices.",
            default_unit="Million Maloti",
        )

        session.add(indicator)
        session.commit()

        saved_indicator = session.get(Indicator, indicator.id)

        assert saved_indicator is not None
        assert saved_indicator.code == "GDP_REAL"
        assert saved_indicator.name == "Real Gross Domestic Product"

    engine.dispose()


def test_indicator_code_is_unique():
    assert Indicator.__table__.columns["code"].unique is True


def test_indicator_name_is_required():
    assert Indicator.__table__.columns["name"].nullable is False


def test_indicator_type_has_default():
    assert Indicator.__table__.columns["indicator_type"].default.arg == "official"


def test_indicator_is_active_by_default():
    assert Indicator.__table__.columns["is_active"].default.arg is True


def test_observation_table_is_registered():
    assert "observations" in Base.metadata.tables


def test_observation_columns_exist():
    expected_columns = {
        "id",
        "indicator_id",
        "dataset_release_id",
        "reference_period",
        "period_start",
        "period_end",
        "value",
        "unit",
        "observation_status",
        "source_reference",
        "notes",
        "created_at",
        "updated_at",
    }

    actual_columns = set(Observation.__table__.columns.keys())

    assert actual_columns == expected_columns


def test_observation_can_be_saved_and_retrieved():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(
            name="Bureau of Statistics",
            abbreviation="BOS",
        )

        dataset = Dataset(
            code="TRADE-QUARTERLY",
            name="Quarterly Foreign Trade Statistics",
            source=source,
        )

        release = DatasetRelease(
            release_code="TRADE-2026-Q2",
            dataset=dataset,
        )

        indicator = Indicator(
            code="IMPORTS",
            name="Merchandise Imports",
            default_unit="Million Maloti",
        )

        observation = Observation(
            indicator=indicator,
            dataset_release=release,
            reference_period="2026-Q2",
            value=Decimal("8052.600000"),
            unit="Million Maloti",
            source_reference="Table 1",
        )

        session.add(observation)
        session.commit()

        saved = session.get(Observation, observation.id)

        assert saved is not None
        assert saved.reference_period == "2026-Q2"
        assert saved.value == Decimal("8052.600000")
        assert saved.unit == "Million Maloti"

    engine.dispose()


def test_observation_can_retrieve_its_indicator():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(name="BOS")
        dataset = Dataset(
            code="CPI-MONTHLY",
            name="Monthly CPI",
            source=source,
        )
        release = DatasetRelease(
            release_code="CPI-2026-10",
            dataset=dataset,
        )
        indicator = Indicator(
            code="CPI",
            name="Consumer Price Index",
        )

        observation = Observation(
            indicator=indicator,
            dataset_release=release,
            reference_period="2026-10",
            value=Decimal("123.020000"),
            unit="Index",
        )

        session.add(observation)
        session.commit()

        assert observation.indicator.code == "CPI"

    engine.dispose()


def test_observation_can_retrieve_its_dataset_release():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(name="BOS")
        dataset = Dataset(
            code="GDP-QUARTERLY",
            name="Quarterly GDP",
            source=source,
        )
        release = DatasetRelease(
            release_code="GDP-2026-Q1",
            dataset=dataset,
        )
        indicator = Indicator(
            code="GDP",
            name="Real GDP",
        )

        observation = Observation(
            indicator=indicator,
            dataset_release=release,
            reference_period="2026-Q1",
            value=Decimal("22633.000000"),
            unit="Million Maloti",
        )

        session.add(observation)
        session.commit()

        assert observation.dataset_release.release_code == "GDP-2026-Q1"

    engine.dispose()


def test_observation_uses_decimal_values():
    value_column = Observation.__table__.columns["value"]

    assert value_column.type.precision == 24
    assert value_column.type.scale == 6


def test_observation_allows_missing_values():
    value_column = Observation.__table__.columns["value"]

    assert value_column.nullable is True


def test_observation_status_has_default():
    assert (
        Observation.__table__.columns[
            "observation_status"
        ].default.arg
        == "actual"
    )


def test_observation_requires_indicator_and_release():
    assert (
        Observation.__table__.columns["indicator_id"].nullable
        is False
    )

    assert (
        Observation.__table__.columns["dataset_release_id"].nullable
        is False
    )


def test_dimension_table_is_registered():
    assert "dimensions" in Base.metadata.tables


def test_dimension_columns_exist():
    expected_columns = {
        "id",
        "code",
        "name",
        "description",
        "classification_system",
        "created_at",
        "updated_at",
    }

    actual_columns = set(Dimension.__table__.columns.keys())

    assert actual_columns == expected_columns


def test_dimension_can_be_saved_and_retrieved():
    engine = create_test_engine()

    with Session(engine) as session:
        dimension = Dimension(
            code="INDUSTRY",
            name="Industry",
            description="Economic activity classification.",
            classification_system="ISIC Rev. 4",
        )

        session.add(dimension)
        session.commit()

        saved_dimension = session.get(Dimension, dimension.id)

        assert saved_dimension is not None
        assert saved_dimension.code == "INDUSTRY"
        assert saved_dimension.name == "Industry"
        assert saved_dimension.classification_system == "ISIC Rev. 4"

    engine.dispose()


def test_dimension_code_is_unique():
    assert Dimension.__table__.columns["code"].unique is True


def test_dimension_name_is_required():
    assert Dimension.__table__.columns["name"].nullable is False


def test_dimension_code_is_required():
    assert Dimension.__table__.columns["code"].nullable is False


def test_dimension_can_have_no_classification_system():
    column = Dimension.__table__.columns["classification_system"]

    assert column.nullable is True


from sqlalchemy.exc import IntegrityError


def test_dimension_member_table_is_registered():
    assert "dimension_members" in Base.metadata.tables


def test_dimension_member_columns_exist():
    expected_columns = {
        "id",
        "dimension_id",
        "parent_id",
        "code",
        "name",
        "description",
        "created_at",
        "updated_at",
    }

    actual_columns = set(DimensionMember.__table__.columns.keys())

    assert actual_columns == expected_columns


def test_dimension_member_can_be_saved_and_retrieved():
    engine = create_test_engine()

    with Session(engine) as session:
        dimension = Dimension(
            code="INDUSTRY",
            name="Industry",
        )

        member = DimensionMember(
            dimension=dimension,
            code="MANUFACTURING",
            name="Manufacturing",
        )

        session.add(member)
        session.commit()

        saved_member = session.get(DimensionMember, member.id)

        assert saved_member is not None
        assert saved_member.code == "MANUFACTURING"
        assert saved_member.name == "Manufacturing"

    engine.dispose()


def test_dimension_member_requires_a_dimension():
    assert (
        DimensionMember.__table__.columns["dimension_id"].nullable
        is False
    )


def test_dimension_member_code_is_required():
    assert (
        DimensionMember.__table__.columns["code"].nullable
        is False
    )


def test_dimension_member_name_is_required():
    assert (
        DimensionMember.__table__.columns["name"].nullable
        is False
    )


def test_dimension_member_code_is_unique_within_dimension():
    engine = create_test_engine()

    with Session(engine) as session:
        dimension = Dimension(
            code="INDUSTRY",
            name="Industry",
        )

        session.add(dimension)
        session.flush()

        first = DimensionMember(
            dimension_id=dimension.id,
            code="01",
            name="Agriculture",
        )

        second = DimensionMember(
            dimension_id=dimension.id,
            code="01",
            name="Manufacturing",
        )

        session.add_all([first, second])

        try:
            session.commit()
            assert False, "Duplicate dimension code was accepted."
        except IntegrityError:
            session.rollback()

    engine.dispose()


def test_same_member_code_can_exist_in_different_dimensions():
    engine = create_test_engine()

    with Session(engine) as session:
        industry = Dimension(
            code="INDUSTRY",
            name="Industry",
        )

        country = Dimension(
            code="COUNTRY",
            name="Country",
        )

        session.add_all([industry, country])
        session.flush()

        session.add_all([
            DimensionMember(
                dimension_id=industry.id,
                code="01",
                name="Agriculture",
            ),
            DimensionMember(
                dimension_id=country.id,
                code="01",
                name="Lesotho",
            ),
        ])

        session.commit()

        assert session.query(DimensionMember).count() == 2

    engine.dispose()


def test_dimension_member_supports_parent_child_hierarchy():
    engine = create_test_engine()

    with Session(engine) as session:
        dimension = Dimension(
            code="INDUSTRY",
            name="Industry",
        )

        parent = DimensionMember(
            dimension=dimension,
            code="MANUFACTURING",
            name="Manufacturing",
        )

        child = DimensionMember(
            dimension=dimension,
            code="TEXTILES",
            name="Textiles and clothing",
            parent=parent,
        )

        session.add(parent)
        session.add(child)
        session.commit()

        assert child.parent.name == "Manufacturing"
        assert parent.children[0].name == "Textiles and clothing"

    engine.dispose()


def test_top_level_dimension_member_can_have_no_parent():
    assert (
        DimensionMember.__table__.columns["parent_id"].nullable
        is True
    )


def test_observation_dimension_table_is_registered():
    assert "observation_dimensions" in Base.metadata.tables


def test_observation_dimension_columns_exist():
    expected_columns = {
        "id",
        "observation_id",
        "dimension_member_id",
        "created_at",
    }

    actual_columns = set(
        ObservationDimension.__table__.columns.keys()
    )

    assert actual_columns == expected_columns


def test_observation_can_be_linked_to_dimension_member():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(name="BOS")

        dataset = Dataset(
            code="GDP-ANNUAL",
            name="Annual GDP",
            source=source,
        )

        release = DatasetRelease(
            release_code="GDP-2024",
            dataset=dataset,
        )

        indicator = Indicator(
            code="GDP",
            name="Real GDP",
        )

        observation = Observation(
            indicator=indicator,
            dataset_release=release,
            reference_period="2024",
            value=Decimal("21789.000000"),
            unit="Million Maloti",
        )

        dimension = Dimension(
            code="INDUSTRY",
            name="Industry",
        )

        member = DimensionMember(
            dimension=dimension,
            code="MANUFACTURING",
            name="Manufacturing",
        )

        session.add_all([observation, member])
        session.flush()

        association = ObservationDimension(
            observation_id=observation.id,
            dimension_member_id=member.id,
        )

        session.add(association)
        session.commit()

        saved_association = session.get(
            ObservationDimension,
            association.id,
        )

        assert saved_association is not None
        assert saved_association.observation_id == observation.id
        assert saved_association.dimension_member_id == member.id

    engine.dispose()


def test_observation_can_have_multiple_dimension_members():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(name="BOS")

        dataset = Dataset(
            code="GDP-ANNUAL",
            name="Annual GDP",
            source=source,
        )

        release = DatasetRelease(
            release_code="GDP-2024",
            dataset=dataset,
        )

        indicator = Indicator(
            code="GDP",
            name="Real GDP",
        )

        observation = Observation(
            indicator=indicator,
            dataset_release=release,
            reference_period="2024",
            value=Decimal("21789.000000"),
            unit="Million Maloti",
        )

        industry = Dimension(code="INDUSTRY", name="Industry")
        price_basis = Dimension(code="PRICE_BASIS", name="Price Basis")

        manufacturing = DimensionMember(
            dimension=industry,
            code="MANUFACTURING",
            name="Manufacturing",
        )

        constant_prices = DimensionMember(
            dimension=price_basis,
            code="CONSTANT",
            name="Constant prices",
        )

        session.add_all([
            observation,
            manufacturing,
            constant_prices,
        ])

        session.flush()

        session.add_all([
            ObservationDimension(
                observation_id=observation.id,
                dimension_member_id=manufacturing.id,
            ),
            ObservationDimension(
                observation_id=observation.id,
                dimension_member_id=constant_prices.id,
            ),
        ])

        session.commit()

        associations = session.query(
            ObservationDimension
        ).filter_by(
            observation_id=observation.id
        ).all()

        assert len(associations) == 2

    engine.dispose()


def test_duplicate_observation_dimension_association_is_rejected():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(name="BOS")

        dataset = Dataset(
            code="GDP-ANNUAL",
            name="Annual GDP",
            source=source,
        )

        release = DatasetRelease(
            release_code="GDP-2024",
            dataset=dataset,
        )

        indicator = Indicator(
            code="GDP",
            name="Real GDP",
        )

        observation = Observation(
            indicator=indicator,
            dataset_release=release,
            reference_period="2024",
            value=Decimal("21789.000000"),
            unit="Million Maloti",
        )

        dimension = Dimension(
            code="INDUSTRY",
            name="Industry",
        )

        member = DimensionMember(
            dimension=dimension,
            code="MANUFACTURING",
            name="Manufacturing",
        )

        session.add_all([observation, member])
        session.flush()

        association_one = ObservationDimension(
            observation_id=observation.id,
            dimension_member_id=member.id,
        )

        association_two = ObservationDimension(
            observation_id=observation.id,
            dimension_member_id=member.id,
        )

        session.add_all([association_one, association_two])

        try:
            session.commit()
            assert False, "Duplicate association was accepted."
        except IntegrityError:
            session.rollback()

    engine.dispose()


def test_observation_dimension_requires_observation():
    assert (
        ObservationDimension.__table__.columns[
            "observation_id"
        ].nullable
        is False
    )


def test_observation_dimension_requires_dimension_member():
    assert (
        ObservationDimension.__table__.columns[
            "dimension_member_id"
        ].nullable
        is False
    )
