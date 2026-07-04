from enum import Enum

class ResponseSignal(Enum):
    File_TYPE_NOT_SUPPORTED = "File type not SUPPORTED "
    FILE_SIZE_EXCEEDED = "File size exceeded "
    FILE_VALIDTED_SUCCESS = "File is valid"
    FILE_UPLOADED_SUCCESS = "File uploaded success"
    FILE_UPLOADED_FAILED = "File upload failed"
    PROCESSING_FALIED="Processing failed"
    PROCESSING_SUCCESS="Processing success"
    

