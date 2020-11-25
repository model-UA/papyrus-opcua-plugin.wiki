#!/bin/python
import os.path
from pprint import pprint

def generate_sitemap(project_dir):
    siteMap = ""

    for root, dirs, files in os.walk(project_dir):
        level = root.replace(project_dir, '').count(os.sep)-1
        indent = ' ' * 2 * (level)
        folderName = os.path.basename(root)

        filepath = root + "/"+ folderName + ".md"
        if(os.path.exists(filepath)):
            title = readPageTitle(filepath)
            #print('{}{}'.format(indent, filepath))
            siteMap += '{} * [{}]({})\n'.format(indent, title,folderName)
        # end if

        subindent = ' ' * 2 * (level + 1)
        for file in files:
            if(file.endswith(".md") and file[:-3] != folderName):
                filepath = os.path.join(root, file)
                title = readPageTitle(filepath)
                #print('{}{}'.format(subindent, title))
                siteMap += '{} * [{}]({})\n'.format(subindent, title, file[:-3])
            # end if
        # end for
    # end for
    print(siteMap)
    return siteMap
# end def 

def readPageTitle(file):
    pageTitle=""
    if(os.path.exists(file)):
        with open(file,'r') as page:
            for line in page :
                if(line.startswith("#")):
                    pageTitle = line
                    break
                # end if
            # end for
        # end with
        pageTitle = pageTitle.replace("#", "").replace("\n", "").strip()
    # end if
    return pageTitle
# end if

def writeSiteMap(siteMap, filepath):
    fileContent = "# [Home](Home)\n\n"+siteMap
    with open(filepath, "w") as siteMapFile:
        siteMapFile.write(fileContent)
    # end with
#end def


if __name__ == "__main__":
    current_dir = os.getcwd()
    pages_dir = os.path.join(current_dir, "pages")
    siteMap = generate_sitemap(pages_dir)
    writeSiteMap(siteMap, current_dir+"/_SideBar.md")
    #page_tree = generate_pages_tree(current_dir)
    #pprint(page_tree)
    #print("------------------\n")
    #sitemap = generate_sitemap(page_tree, page_tree["pages"])