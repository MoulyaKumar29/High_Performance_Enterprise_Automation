from src.database.query_optimizer import explain_query, main


def test_explain_query_uses_status_index(capsys):

    query = """
        SELECT *
        FROM tasks
        WHERE status = ?
    """

    explain_query(query, ("pending",))

    output = capsys.readouterr().out

    assert "SEARCH tasks USING INDEX ix_tasks_status" in output


def test_main_compares_query_plans(capsys):

    main()

    output = capsys.readouterr().out

    assert "INDEXED QUERY" in output
    assert "SEARCH tasks USING INDEX ix_tasks_status" in output

    assert "NON-INDEXED QUERY" in output
    assert "SCAN tasks" in output