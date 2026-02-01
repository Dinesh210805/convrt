"""
Entry point for the convrt application.
Run with: python -m convrt
"""

from convrt.modern_app import ConvrtApp


def main():
    """Main entry point for convrt."""
    app = ConvrtApp()
    app.run()


if __name__ == "__main__":
    main()
