import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    This is a demo to show how to deploy a marimo notebook to render.
    """)
    return


@app.cell
def _():
    print('hello, world!')
    return


if __name__ == "__main__":
    app.run()
