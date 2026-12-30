from faq import load_sections, search

sections = load_sections()


def title_for(question):
    section = search(question, sections)
    return section["title"] if section else None


def test_faq_is_loaded():
    assert len(sections) >= 7


def test_library_timings():
    assert title_for("When does the library open?") == "Library timings"


def test_hall_ticket():
    assert title_for("How do I get my hall ticket?") == "Exam hall ticket"


def test_attendance():
    assert title_for("What attendance do I need?") == "Attendance rule"


def test_unrelated_question():
    assert title_for("Who won the cricket match?") is None


def test_fee_payment():
    assert title_for("How do I pay my fee?")== "Fee payment"
def test_library_book_return():
    assert title_for("When should I return my borrowed book?") == "Library fines"


def test_hostel_stay():
    assert title_for("Where can I stay inside campus?") == "Hostel rules"


def test_bonafide_certificate():
    assert title_for("How do I obtain proof that I study here?") == "Bonafide certificate"