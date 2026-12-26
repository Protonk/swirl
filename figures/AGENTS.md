# Swirl figures

The [catalogue](README.md) links each printed page to its printer. Edit the source HTML, template or scripts beside the printer. For After you, Openwork and Three clocks use the templates in their figure directories. From the root run `python3 -m swirl.editions write`, then [check the copies](../tests/README.md#single-file-editions). Keep the published addresses stable.

Watch for **rounding intrusions**. A change in where we round can change what a sight tells us. Before explaining a feature of a picture, compare the arriving reports, the ink deposited and the developed pixels. Say which operation first introduced the feature.

In [One star](starry-night/README.md#one-star), rounding the two recovered coefficients to the nearest integers misses eight readings in the original fan and ten in the denser one. Replaying the two separate position stores settles both cases. See [the finite check](../tests/test_night.py).
