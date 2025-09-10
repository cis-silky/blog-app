from rest_framework.renderers import JSONRenderer


class StatusJSONRenderer(JSONRenderer):

    def render(self, data, accepted_media_type=None, renderer_context=None):
        response = renderer_context.get("response", None)

        if response and isinstance(data, dict):
            data["status_code"] = response.status_code

        return super(StatusJSONRenderer, self).render(
            data, accepted_media_type, renderer_context
        )
