import pytest
from skosprovider_sqlalchemy.models import Collection
from skosprovider_sqlalchemy.models import Concept
from skosprovider_sqlalchemy.models import ConceptScheme
from skosprovider_sqlalchemy.models import Label
from skosprovider_sqlalchemy.models import LabelType
from skosprovider_sqlalchemy.models import Language
from skosprovider_sqlalchemy.models import Note
from skosprovider_sqlalchemy.models import NoteType
from skosprovider_sqlalchemy.models import Source
from skosprovider_sqlalchemy.models import Visitation
from sqlalchemy import select
from sqlalchemy import text
from sqlalchemy.orm import Session

from atramhasis.scripts import delete_scheme


@pytest.fixture()
def fk_session(db_engine):
    """A session that enforces foreign keys, which SQLite does not do by default."""
    is_sqlite = db_engine.dialect.name == "sqlite"
    with db_engine.connect() as connection:
        if is_sqlite:
            connection.execute(text("PRAGMA foreign_keys=ON"))
            connection.commit()
        with Session(bind=connection) as session:
            yield session
            session.rollback()
        if is_sqlite:
            connection.execute(text("PRAGMA foreign_keys=OFF"))
            connection.commit()


class TestDeleteScheme:
    def test_delete_conceptscheme_with_label_note_and_source(self, fk_session):
        label = Label("Unused", language_id="en")
        note = Note("A note", "note", "en")
        source = Source("A source")
        conceptscheme = ConceptScheme(
            uri="urn:x-test:unused", labels=[label], notes=[note], sources=[source]
        )
        fk_session.add(conceptscheme)
        fk_session.flush()
        ids = [(type(x), x.id) for x in (conceptscheme, label, note, source)]
        fk_session.expunge_all()

        delete_scheme.delete_scheme(fk_session, ids[0][1])

        assert [fk_session.get(model, id_) for model, id_ in ids] == [None] * 4

    def test_delete(self, db_session):
        query = select(ConceptScheme.id)
        scheme_ids = db_session.execute(query).scalars().all()
        for scheme_id in scheme_ids:
            delete_scheme.delete_scheme(db_session, scheme_id)

        assert len(db_session.execute(select(ConceptScheme)).all()) == 0
        assert len(db_session.execute(select(Concept)).all()) == 0
        assert len(db_session.execute(select(Collection)).all()) == 0
        assert len(db_session.execute(select(Note)).all()) == 0
        assert len(db_session.execute(select(Source)).all()) == 0
        assert len(db_session.execute(select(Visitation)).all()) == 0
        assert len(db_session.execute(select(Label)).all()) == 0
        assert len(db_session.execute(select(LabelType)).all()) != 0
        assert len(db_session.execute(select(NoteType)).all()) != 0
        assert len(db_session.execute(select(Language)).all()) != 0
