from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Bookmarks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadBookmarks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CollaborationInterests(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCollaborationInterests(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    author_id: Optional[Union[int, float]]=None
    body: str
    created_at_dt: Optional[Any]=None


class ReadComments(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    author_id: Optional[Union[int, float]]=None
    body: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class IdeaTags(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    tag_id: Optional[Union[int, float]]=None


class ReadIdeaTags(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    tag_id: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Ideas(BaseModel):
    author_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    problem_statement: Optional[str]=None
    solution: Optional[str]=None
    target_market: Optional[str]=None
    stage: Optional[str]=None
    category: Optional[str]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadIdeas(BaseModel):
    author_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    problem_statement: Optional[str]=None
    solution: Optional[str]=None
    target_market: Optional[str]=None
    stage: Optional[str]=None
    category: Optional[str]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    type: str
    source_user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    type: str
    source_user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    bio: Optional[str]=None
    skills: Optional[str]=None
    location: Optional[str]=None
    avatar_url: Optional[str]=None
    linkedin_url: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    bio: Optional[str]=None
    skills: Optional[str]=None
    location: Optional[str]=None
    avatar_url: Optional[str]=None
    linkedin_url: Optional[str]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    name: str


class ReadTags(BaseModel):
    name: str
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Votes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadVotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostCollaborationInterests(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCollaborationInterestsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    bio: Optional[str]=None
    skills: Optional[str]=None
    location: Optional[str]=None
    avatar_url: Optional[str]=None
    linkedin_url: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    bio: Optional[str]=None
    skills: Optional[str]=None
    location: Optional[str]=None
    avatar_url: Optional[str]=None
    linkedin_url: Optional[str]=None

    class Config:
        from_attributes = True



class PostIdeaTags(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    tag_id: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    type: str = Field(..., max_length=50)
    source_user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    type: str = Field(..., max_length=50)
    source_user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    idea_id: Optional[Union[int, float]]=None
    author_id: Optional[Union[int, float]]=None
    body: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Optional[Union[int, float]]=None
    author_id: Optional[Union[int, float]]=None
    body: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostVotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    name: str = Field(..., max_length=50)

    class Config:
        from_attributes = True



class PutVotesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeaTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Optional[Union[int, float]]=None
    tag_id: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostIdeas(BaseModel):
    author_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    problem_statement: Optional[str]=None
    solution: Optional[str]=None
    target_market: Optional[str]=None
    stage: Optional[str]=None
    category: Optional[str]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeasId(BaseModel):
    id: str = Field(..., max_length=100)
    author_id: Optional[Union[int, float]]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    problem_statement: Optional[str]=None
    solution: Optional[str]=None
    target_market: Optional[str]=None
    stage: Optional[str]=None
    category: Optional[str]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookmarks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookmarksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    idea_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=50)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCollaborationInterestsIdQueryParams(BaseModel):
    """Query parameter validation for get_collaboration_interests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCollaborationInterestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_collaboration_interests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookmarksIdQueryParams(BaseModel):
    """Query parameter validation for get_bookmarks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdeaTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_idea_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVotesIdQueryParams(BaseModel):
    """Query parameter validation for get_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_votes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdeasIdQueryParams(BaseModel):
    """Query parameter validation for get_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeaTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_idea_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeasIdQueryParams(BaseModel):
    """Query parameter validation for delete_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookmarksIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookmarks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
