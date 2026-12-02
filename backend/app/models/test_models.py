
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.models import Base, Dataset, Source


def create_test_engine():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    return engine


def test_source_table_is_registered():
    assert "sources" in Base.metadata.tables


def test_dataset_table_is_registered():
    assert "datasets" in Base.metadata.tables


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

    actual_columns = set(Source.__table__.columns.keys())

    assert actual_columns == expected_columns


def test_source_can_be_saved_and_retrieved():
    engine = create_test_engine()

    with Session(engine) as session:
        source = Source(
            name="Bureau of Statistics",
            abbreviation="BOS",
            website_url="https://www.bos.gov.ls",
            description="Official statistical agency of Lesotho.",
        )

        session.add(source)
        session.commit()

        saved_source = session.get(Source, source.id)

        assert saved_source is not None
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
        assert source.datasets[0].source_id == source.id

    engine.dispose()


def test_dataset_code_is_unique():
    assert Dataset.__table__.columns["code"].unique is True


def test_dataset_requires_a_source():
    assert Dataset.__table__.columns["source_id"].nullable is False
