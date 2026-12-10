class Backend:
    def list_devices(self):
        """Return list of dicts: {id, kind: keyboard|mouse, name}."""
        raise NotImplementedError
    def apply(self, config):
        """Make the OS honour the config (device->seat routing)."""
        raise NotImplementedError
