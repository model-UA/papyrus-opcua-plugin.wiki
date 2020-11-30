# UI

The UI module extends the context menu inside the model explorer. The Context Menu extensions are only visible if the underlying model is a UANodeSet Model, i.e. the model was created with within the OPC UA Architecture Domain. 

## Import Menu Extension

The "Update NodeSet" and "Import NodeSet Model" extend the import Context menu entry. Via the former a NodeSet xml file can be read an in and the underlying UML Model will be updated that it matches the NodeSet. The "Import NodeSet Model" loads a Model created with the OPC UA Architecture Domain and imports the package.

## Export Menu Extension

The "Export NodeSet Informationmodel" allows the export of the NodeSet to a selectable location.