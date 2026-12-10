# SmartSandbox
SmartSandbox user guide - content follows the interface language

*[English](help-en-US.md) · [Čeština](help-cs.md) · [Deutsch](help-de.md) · [Español](help-es.md) · [Français](help-fr.md) · [Italiano](help-it.md) · [日本語](help-ja.md) · [한국어](help-ko.md) · [Polski](help-pl.md) · [Português (Brasil)](help-pt-BR.md) · [Русский](help-ru.md) · [Türkçe](help-tr.md) · [简体中文](help-zh-Hans.md) · [繁體中文](help-zh-Hant.md)*


## Quick start
- Plot objects
  - Pick an arrow, route, area, text or mark tool, then click on the map as prompted to finish drawing.
- Switch views
  - Use View to cycle between 2D, 3D and split view; in 3D you can adjust terrain, lighting and weather.
- Trim the sandbox
  - Turn on the physical sandbox to trim the current map extent into a local 3D scene, then adjust the exaggeration and base style.
- Play the replay
  - Set object time spans and camera keyframes on the timeline, then press Play or Space to start the replay.

![Interface overview](media/overview.png)


## Interface overview
The window has five areas from top to bottom. Knowing them makes plotting and replay much faster.
- Title bar: app icon, Back / Home / Forward, settings, help, and an Update button that appears only when a new version is available.
- Toolbar: file, undo and redo, drawing tools, timeline, presentation, locate, sandbox and environment.
- Map workspace: a 2D map on top and a 3D scene below; use View to switch between single pane and split view.
- Properties panel and timeline: select an object to edit its properties; the timeline controls when objects appear and holds camera keyframes.

## Toolbar at a glance
The image below shows the top toolbar. The table walks through every icon from left to right; drawing tools take points by clicking on the map, press Esc to cancel and Enter to finish.

![Toolbar at a glance](media/toolbar.png)

### Files and data
- File
  - New, open, save, import and export
- Save / Undo / Redo
  - Save the current sandbox; undo or redo the last action (Ctrl+S / Ctrl+Z / Ctrl+Y).

### Drawing tools
- Select
  - Select and move objects; press Delete to remove the selection.
- Arrow
  - Click the tail, then the head. Good for showing a one-way direction of movement.
  - Click three or more control points in order to trace a curved route.
- Swallowtail / pincer
  - Use several control points to draw special arrows that express encirclement or a pincer move.
- Route
  - Click several points in order to build a polyline, ideal for routes and supply lines.
- Area
  - Click three or more vertices to enclose an area, useful for marking zones of responsibility or situations.
- Text
  - Click to place a label on the map; edit its text and style in the right-hand panel.
- Mark
  - Click to place a point mark; change its icon from the symbol library.
- GPX track
  - Import a GPX file to overlay a track recorded elsewhere onto the map.

### Timeline and replay
- Timeline
  - Show or hide the replay timeline, and set object time spans and camera keyframes.
- Present
  - Play the replay in full screen, ideal for presentations.

### Views and scenes
- Locate
  - Locate offers three ways: device position, longitude/latitude coordinates and place-name search (free service, no API key required).
- Sandbox
  - Turn on the physical sandbox to trim the current map extent into a local 3D scene, then adjust the exaggeration and base style.
- Environment
  - Adjust lighting, shadows and weather in the 3D scene.
- Basemap
  - Switch between terrain, imagery, streets, dark gray or a custom basemap.
- View mode
  - Use View to cycle between 2D, 3D and split view; in 3D you can adjust terrain, lighting and weather.

![Drawing tools](media/draw.png)


## Three ways to locate
- Device location
  - Get the current position through the system location service and jump to it. Location permission is needed on first use.
- Coordinates
  - Enter latitude and longitude to jump to a target, or switch to mark mode to create a mark at given coordinates.
- Place name
  - Search by place name and jump to it. Place search uses ArcGIS services and needs a working network connection.

![Three ways to locate](media/locate.png)


## Views and scenes
Press V to cycle between the 2D map, the 3D scene and split view. In split view the camera extent stays in sync.
- 2D map
- 3D scene
- Split view
The 3D scene supports terrain relief, imagery and street basemaps; camera tilt and heading can be adjusted in the toolbar readout.

## Physical sandbox
The sandbox trims the current 2D map extent into a local 3D scene, making it easier to see terrain and the spatial relation of your plotting.
- On/off: generates a sandbox from the current map extent; changing the extent re-trims it. Terrain exaggeration: amplifies elevation differences from 1x to 5x.
- Base: side walls can be shown and coloured; the background colour sets off the block. The status bar shows the centre elevation for verification.
- Note: toggling the sandbox rebuilds the 3D scene, so the camera may need to be aimed again.

![Physical sandbox](media/table.png)


## Environment and weather
- Lighting: set a date and hour; the sun moves with them. Shadows and their strength can be enabled, and a time-of-day animation is available.
- Weather: sunny, cloudy, rain, snow and fog, with adjustable intensity. The global 3D scene uses native weather; the physical sandbox simulates it as an overlay.
- Weather and lighting only change how the scene looks; they never alter plotted data or geographic positions.

## Timeline and replay
- Object time span: select an object and set its start and end time; during playback it appears or hides accordingly.
- Camera keyframes: record camera position, tilt and heading at a given time; playback eases smoothly between keyframes.
- Press Space to play or pause; Stop returns to the beginning; Present plays full screen, ideal for a briefing.

![Timeline and replay](media/timeline.png)


## Files and data
- New clears the current sandbox; Open loads a saved project; Save (Ctrl+S) writes plotted objects, sandbox and environment settings to a local file.
- GPX tracks can be imported. All data stays on this machine and is never uploaded automatically.

## Subscription required
The SmartSandbox monthly subscription includes saving and opening sandboxes, print layouts, and video recording. Subscribe to keep using this feature.
- Until you subscribe, the watermark cannot be turned off and stays at full strength. Subscribe to turn it off or make it fainter.
- Microsoft Store is unavailable right now (development build or not yet published). Install the store release and try again.
- Subscription activated
- The subscription did not complete. Please try again later.

## Settings and personalisation
Click the gear in the title bar to open Settings: switch interface language and theme, configure the watermark, set startup and tray icon, and view diagnostics.
Language and theme changes take effect immediately; interface text, including this page, follows the chosen language.

![Settings and personalisation](media/settings.png)


## Keyboard shortcuts
- Ctrl + Z
  - Undo the last action
- Ctrl + Y
  - Redo the undone action
- Ctrl + S
  - Save the current project
- Delete
  - Delete the selected object
- R
  - Reverse the arrow direction
- Enter
  - Finish the current drawing
- Esc
  - Cancel drawing or selection
- Space
  - Play / pause the replay
- V
  - Cycle through views

## Frequently asked questions

### Why is the first map load slow?
The first launch downloads basemap and terrain data, which is normal; later loads are much faster.

### Why do place search or basemaps fail to load?
Check your network connection. Basemaps and place search both use free public services; no API Key is required.

### Why does terrain exaggeration show no change?
Make sure the sandbox is on. Exaggeration scales elevation tiles, so flat areas change little; the status bar elevation helps verify.

### Why is sandbox weather hard to notice?
The sandbox is a local scene where native weather is unavailable; weather is simulated as an overlay. Try increasing its intensity.

### Why is there no Update button in the title bar?
It appears only when the Store detects a newer version; if you are up to date, the button stays hidden.

![Help](media/help.png)


---
[Support home](../index.md) · [隐私政策](../privacy.md)
