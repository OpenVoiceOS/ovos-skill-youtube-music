> # ⚠️ DEPRECATED
>
> The successor of this skill is the
> [`ovos-media-provider-youtube-music`](https://github.com/OpenVoiceOS/ovos-media-provider-youtube-music)
> plugin ([PyPI](https://pypi.org/project/ovos-media-provider-youtube-music/)).
> [`ovos-ocp-pipeline-plugin`](https://github.com/OpenVoiceOS/ovos-ocp-pipeline-plugin)
> 1.3.0a1 or later loads it without configuration.
> [How media providers work](https://github.com/OpenVoiceOS/ovos-media/blob/dev/docs/media-providers.md)
>
> This skill still gives the better result for this request:
>
> - "play zz top" (an artist, an album or a playlist)

# <img src='./ui/ytmus.png' width='50' height='50' style='vertical-align:bottom'/> Youtube Music Skill

Youtube Music OCP Skill

## About

search Youtube Music by voice!

![](./gui.gif)

## Examples

* "play António Variações"

## Settings

you can add queries to skill settings that will then be pre-fetched on skill load

this populates the featured_media entries + provides fast matching against cached entries

```javascript
{    
"featured":  ["zz top", "ai covers", "frank sinatra"]
}
```

a local cache of entries can be found at `~/.cache/OCP/Youtube.json`


## Credits
JarbasAl

## Category
**Entertainment**

## Tags
- youtube
- common play
- music
