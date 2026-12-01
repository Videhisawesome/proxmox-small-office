# Synthetic device reconciliation

This reference model uses fictional device IDs and the documentation-only address block 192.0.2.0/24. It does not connect to a network. Its two outputs are bindings removed first and new bindings to apply second. Missing AP observations update neither presence nor any other device's metadata. Run from the project root:

```sh
python3 -m unittest discover -s demo -v
```
