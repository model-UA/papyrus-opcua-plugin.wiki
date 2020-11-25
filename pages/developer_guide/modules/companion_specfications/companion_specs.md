# Companion Specifications and Base NodeSet Model

Currenlty only Companion Specification Information Models are supported. 

The UML Models for the companion specifications are located at.ac.tuwien.auto.modelua.papyrus.opcua.librareis plugin under resources/libraries.

## Adding a new Companion Specification

To add a new Compion Specification create a OPC UA Diagram with the name of the NodeSet file as the name of the model and the root element. Then use the "Update NodeSet" import option to load the content. All the containing elements of the NodeSet will be added to this model including the defined namespace. 

Create a new folder in resources/libraries with the same name of the companion specification and copy the created project files including the NodeSet file. 

To make the specification visible in Papyrus open the plugin.xml file inside at.ac.tuwien.auto.modelua.papyrus.opcua.libraries and open the extensions tab. Add a new org.eclipse.papyrus.uml.extensionpoints.UMLLibrary extension and configure the paths accordingly. 

Next open OpcUaLibraryResources.java inside the package at.ac.tuwien.auto.modelua.papyrus.opcua.libraries. Add a new entry NAMESPACE_PACKAGE_MAPPING. Use the namespace URI as the key and the file location as value. The constant LIBRARIES_PATHMAP provides the location to the libraries folder inside the plugin.

## Updating Companion Specifications

To update an already created Companion Specification project, the entry of the companion specification needs do be deleted/deactivated inside OpcUaLibraryResources.java. 

Then debug the Application as Eclipse Application and open the corresponding UML model from the libraries folder. Now use the "Update NodeSet" Import option to update the content. 
