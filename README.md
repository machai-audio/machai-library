# Machai library

Free sound libraries for Machai and the effects: Phaser, Sidechain and EQ by Machai. They're listed on
[machai.samuel-roach.com/library](https://machai.samuel-roach.com/library).

## Installing a library

You need the plugin installed first.

1. Download the library. It's a single file named for its plugin (`.machai-library`,
   `.phaser-library`, `.sidechain-library` or `.eq-library`); you don't need to unzip it.
2. Open the plugin and click the sound name at the top to open the sound browser.
3. Choose **Install Library…** and pick the file, or drag the file onto the plugin window.
4. The library appears as its own folder in the browser, next to your sounds.

## Adding a library

Open a pull request that adds a folder `libraries/<id>/`, where the id is the library's name
in lower case with dashes, holding:

- `<id>.<plugin>-library`: the library file, exported from the plugin's sound browser
  (`<id>.phaser-library` for Phaser, say).
- `library.json`: what the website shows.

```json
{
  "name": "First Light",
  "author": "Your name",
  "description": "Forty pads and plucks for slow, bright tracks.",
  "plugins": ["machai"],
  "minVersion": "0.1",
  "sounds": 40
}
```

`plugins` lists the plugin the sounds are for (`machai`, `phaser`, `sidechain` or `eq`), and `minVersion` is the oldest plugin
version they work with.

A check runs on every pull request. Once it's merged, the library appears on the website.


## Licence

Each library is shared for anyone to use in their music, free, including commercially.
Submitting one means you agree to that.
